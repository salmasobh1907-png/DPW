# 3. Fingerprints — proof of what was handed over, and when

A fingerprint (SHA-256) is a short code made from a file's exact bytes. Change one
character and the code changes completely. It proves the file someone holds later is the
same one that was handed over.

## The handover commit
- Repository: `salmasobh1907-png/DPW`, branch `claude/quirky-babbage-c0i8yh`
- Handover commit: `7cdd8a47a192ce44ca0777775b38eb63fbf129ee`
- The commit date on GitHub is an independent timestamp (GitHub's servers, not this computer).

## Suggested git tag
Tag the handover commit so it has a stable name:
```
git tag -a handover-2026-12-01 7cdd8a47a192ce44ca0777775b38eb63fbf129ee -m "IT handover, dummy-data prototype, 1 Dec 2026"
git push origin handover-2026-12-01
```
*(Not pushed automatically — run it yourself, or tell me to.)*

## Per-file manifest
`authorship/MANIFEST.sha256` lists the SHA-256 of every handover file. Rebuild and compare:
```
sha256sum -c authorship/MANIFEST.sha256
```
Every line must say `OK`.

## The handover ZIP
The ZIP sent to IT has its own fingerprint, given in `5_AUTHORSHIP_STATEMENT.md` and in the
e-mail. A ZIP's code changes if it is re-zipped, even with the same files inside, so the
**per-file manifest above is the reliable check**; the ZIP code only identifies one exact
ZIP build.

## How IT checks it on their side
- Windows: `certutil -hashfile <file> SHA256`
- Mac/Linux: `shasum -a 256 <file>` or `sha256sum <file>`
- Compare the result to the manifest / the number in the e-mail. Same number = same file.

## Not verified
- A **trusted third-party timestamp** (e.g. a timestamping authority) is stronger than a
  local clock. We do **not** have one yet. The GitHub commit date and the sent-e-mail date
  (mail server) are the independent timestamps we do have.
