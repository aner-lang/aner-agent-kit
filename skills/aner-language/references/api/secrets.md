# secrets in Aner 0.1.3

See the requirements of the selected operation.

`import aner.secrets`

## secrets.dotenv

```text
secrets.dotenv(path: String, name: String) -> SecretRef
```

Create an opaque read-only reference to one key in an explicitly selected .env file. Construction validates and retains an absolute path without reading the file; each consumer resolution reads that file only and never mutates the process environment. POSIX requires a 0600 regular single-link file owned by the current user, with no symlink path components; Windows requires a regular file without a final reparse point, subject to OS access policy. Supports literal single-line NAME=value assignments with optional export, quotes and comments; no interpolation or escape evaluation. Files are bounded to 1 MiB and target credentials to 8192 visible ASCII bytes. Time and descriptor space O(p + n) for path/name bytes; resolution work O(f) for bounded file bytes f.

## secrets.env

```text
secrets.env(name: String) -> SecretRef
```

Create an opaque reference to a process environment variable, resolved at request time. No .env file is loaded automatically and no raw-value API is provided. Time and descriptor space O(n) for name bytes n.

## secrets.file

```text
secrets.file(name: String) -> SecretRef
```

Create an opaque reference to an explicitly managed Aner file credential. Configure with aner secrets set NAME --store file. Files use owner-only storage on POSIX and are plaintext, not an encrypted vault. No arbitrary file path or raw-value export is accepted. Time and descriptor space O(n); resolution reads bounded credential bytes.

## secrets.stored

```text
secrets.stored(name: String) -> SecretRef
```

Create an opaque reference to a managed operating-system credential. Configure it with aner secrets set NAME; use the OS credential service rather than source literals. Native macOS/Windows storage is implemented; Linux system storage is unavailable in this release. Time and descriptor space O(n); resolution depends on the operating-system service.
