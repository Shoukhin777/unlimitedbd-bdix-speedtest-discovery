# UnlimitedBD BDIX Speedtest Discovery

Created and owned by Shoukhin.

Reconcile explicitly sourced and authorized Bangladesh bandwidth-test server catalog records, applying freshness, declared network affiliation and capacity filters.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Run the included synthetic example with the CLI.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Operator-collected catalog records with HTTPS root origins, source references, verified-at timestamps, declared capacity, test permission and network claims.

Output: Deduplicated eligible origins with explicit provenance and rejected entries with reasons.

Limitations: Catalog discovery and filtering only, not Internet search, live speed testing or independent validation of BDIX or ISPAB-NIX membership. All example claims are synthetic. Do not test an origin without explicit authorization.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Bdix #Speedtest #Bangladesh #ServerCatalog #Networking #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
