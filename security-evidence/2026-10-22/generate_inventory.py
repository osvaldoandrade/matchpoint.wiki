#!/usr/bin/env python3
"""Generate a source CycloneDX 1.6 SBOM and Cargo inventory from locked metadata.

Python 3.11+. Run cargo metadata --locked --format-version 1 > metadata.json
in the exact source checkout before running this script. No runtime secrets or
application configuration are read. This is not a binary composition attestation.
"""
import argparse
import csv
import datetime
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tomllib
from urllib.parse import quote


def generate(source, metadata, output, timestamp):
    dirty = subprocess.check_output(['git', '-C', str(source), 'status', '--porcelain', '--untracked-files=no'], text=True)
    if dirty:
        raise ValueError('Use a source checkout without tracked modifications.')
    manifest = tomllib.loads((source / 'Cargo.toml').read_text())
    lock = tomllib.loads((source / 'Cargo.lock').read_text())
    revision = subprocess.check_output(['git', '-C', str(source), 'rev-parse', 'HEAD'], text=True).strip()
    root = next(p for p in metadata['packages'] if p['id'] == metadata['resolve']['root'])
    packages = {p['id']: p for p in metadata['packages']}
    locked = {(p['name'], p['version']): p for p in lock['package']}
    nodes = {p['id']: p for p in metadata['resolve']['nodes']}
    direct = {d['pkg']: d['dep_kinds'] for d in nodes[root['id']]['deps']}
    refs = {pid: 'pkg:cargo/' + p['name'] + '@' + quote(p['version'], safe='') for pid, p in packages.items()}
    refs[root['id']] = 'matchpoint-source-' + revision
    components, rows = [], []
    for pid, p in sorted(packages.items(), key=lambda x: (x[1]['name'], x[1]['version'])):
        if pid == root['id']:
            continue
        entry = locked[(p['name'], p['version'])]
        kinds = direct.get(pid)
        relationship = ('direct:' + ','.join(sorted({k['kind'] or 'runtime' for k in kinds}))) if kinds else 'transitive'
        component = {'type': 'library', 'bom-ref': refs[pid], 'name': p['name'],
                     'version': p['version'], 'purl': refs[pid],
                     'hashes': [{'alg': 'SHA-256', 'content': entry['checksum']}],
                     'licenses': [{'expression': p['license']}] if p['license'] else [{'license': {'name': 'NOASSERTION'}}],
                     'properties': [{'name': 'matchpoint:relationship', 'value': relationship},
                                    {'name': 'matchpoint:inventory-scope', 'value': 'all Cargo targets; includes build and development dependencies'}]}
        if kinds:
            component['properties'].append({'name': 'matchpoint:direct-targets', 'value': json.dumps(kinds, sort_keys=True)})
        if p.get('repository'):
            component['externalReferences'] = [{'type': 'vcs', 'url': p['repository']}]
        components.append(component)
        rows.append([p['name'], p['version'], relationship, p['license'] or 'NOASSERTION', entry['checksum'], refs[pid], p['source']])
    graph = {refs[pid]: sorted({refs[d['pkg']] for d in n['deps']}) for pid, n in nodes.items()}
    by_name = {p['name']: p for p in packages.values()}
    native = []
    definitions = [
        ('aws-lc-sys', 'AWS-LC', 'aws-lc/include/openssl/base.h', r'AWSLC_VERSION_NUMBER_STRING\s+"([^"]+)"', 'Bundled licenses in aws-lc-sys'),
        ('libsqlite3-sys', 'SQLite', 'sqlite3/sqlite3.h', r'SQLITE_VERSION\s+"([^"]+)"', 'Public domain; see bundled SQLite notice'),
    ]
    for parent, name, filename, pattern, license_name in definitions:
        p = by_name[parent]
        header = Path(p['manifest_path']).parent / filename
        version = re.search(pattern, header.read_text()).group(1)
        native.append((parent, name, version, filename, license_name))
    native.append(('zstd-sys', 'Zstandard', by_name['zstd-sys']['version'].split('+zstd.')[1], 'Cargo package version', 'BSD-3-Clause'))
    for parent, name, version, evidence, license_name in native:
        ref = 'native:' + name + '@' + version
        components.append({'type': 'library', 'bom-ref': ref, 'name': name, 'version': version,
                           'licenses': [{'license': {'name': license_name}}],
                           'properties': [{'name': 'matchpoint:contained-in', 'value': refs[by_name[parent]['id']]},
                                          {'name': 'matchpoint:version-evidence', 'value': evidence}]})
        graph[refs[by_name[parent]['id']]].append(ref)
        graph[ref] = []
    font = source / 'assets/fonts/PxPlus_IBM_VGA_8x16.ttf'
    font_ref = 'font:PxPlus-IBM-VGA-8x16'
    components.append({'type': 'file', 'bom-ref': font_ref, 'name': font.name,
                       'hashes': [{'alg': 'SHA-256', 'content': hashlib.sha256(font.read_bytes()).hexdigest()}],
                       'licenses': [{'expression': 'CC-BY-SA-4.0'}],
                       'properties': [{'name': 'matchpoint:upstream-pack-version', 'value': '2.2'}]})
    graph[refs[root['id']]].append(font_ref)
    graph[font_ref] = []
    bom = {'$schema': 'http://cyclonedx.org/schema/bom-1.6.schema.json', 'bomFormat': 'CycloneDX',
           'specVersion': '1.6', 'version': 1,
           'metadata': {'timestamp': timestamp,
                        'component': {'type': 'application', 'bom-ref': refs[root['id']], 'name': 'MatchPoint',
                                      'version': manifest['package']['version'], 'licenses': [{'expression': 'MIT'}],
                                      'externalReferences': [{'type': 'vcs', 'url': 'https://github.com/osvaldoandrade/matchpoint/tree/' + revision}]},
                        'properties': [{'name': 'matchpoint:source-revision', 'value': revision},
                                       {'name': 'matchpoint:inventory-type', 'value': 'source; all Cargo targets, dev/build dependencies, three bundled native libraries, font; not a deployed binary or full recursively expanded native-vendor SBOM'},
                                       {'name': 'matchpoint:cargo-lock-sha256', 'value': hashlib.sha256((source / 'Cargo.lock').read_bytes()).hexdigest()}]},
           'components': components, 'dependencies': [{'ref': ref, 'dependsOn': sorted(set(deps))} for ref, deps in sorted(graph.items())]}
    assert {(p['name'], p['version']) for p in packages.values()} == set(locked)
    assert len(rows) == len(lock['package']) - 1
    assert {c['bom-ref'] for c in components} | {refs[root['id']]} == set(graph)
    assert all(set(deps) <= set(graph) for deps in graph.values())
    output.mkdir(parents=True, exist_ok=True)
    (output / 'matchpoint-source.cdx.json').write_text(json.dumps(bom, ensure_ascii=False, separators=(',', ':')) + '\n')
    with (output / 'cargo-components.csv').open('w', newline='') as f:
        writer = csv.writer(f, lineterminator='\n')
        writer.writerow(['name', 'version', 'relationship', 'declared_license', 'crate_sha256', 'purl', 'registry'])
        writer.writerows(rows)
    print(json.dumps({'cargo_components': len(rows), 'native_components': len(native), 'font_components': 1,
                      'sbom_components': len(components), 'application_roots': 1, 'revision': revision}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--metadata', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--timestamp', default=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    args = parser.parse_args()
    generate(args.source, json.loads(args.metadata.read_text()), args.output, args.timestamp)
