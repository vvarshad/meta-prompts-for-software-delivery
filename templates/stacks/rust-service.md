# Rust Service Stack Snippet

Use this snippet in your custom `AGENTS.md` to define standard commands and rules for Rust backend applications.

## Technical Stack
- **Language**: Rust (Stable Edition)
- **Web Framework**: Axum or Actix-web
- **Async Runtime**: Tokio
- **Serialization**: Serde
- **Linter & Formatter**: Clippy & Rustfmt
- **Database Driver / ORM**: SQLx or Diesel

## Standard Commands
- **Build Application**: `cargo build`
- **Run Locally**: `cargo run`
- **Check Compilation**: `cargo check`
- **Run Linter**: `cargo clippy --all-targets -- -D warnings`
- **Format Code**: `cargo fmt`
- **Run Tests**: `cargo test`

## Architectural Directory Structure
```
├── src/
│   ├── api/                 # Endpoint handlers and route mappings
│   ├── config.rs            # Application configuration structures
│   ├── error.rs             # Custom Error enum and Axum IntoResponse impl
│   ├── models.rs            # Structs representing DB schema or API objects
│   ├── services.rs          # Service layer executing business actions
│   └── main.rs              # App config, DB pooling, and server start
├── tests/
│   └── integration_tests.rs # Multi-module integration test suites
├── Cargo.toml
├── Cargo.lock
└── README.md
```

## Standard Development & Coding Rules
1. **Zero Panics**: Avoid calling `.unwrap()` or `.expect()` in runtime code. Use pattern matching (`match`, `if let`) or error propagation (`?`) instead. Keep `.expect()` limited to test files.
2. **Explicit Error Enums**: Define a central error `enum` representing all potential failure modes (e.g. database errors, configuration missing, parsing failures) using the `thiserror` crate.
3. **Async Practices**: Design route handlers as asynchronous functions executing on the `tokio` runtime. Offload blocking CPU-heavy tasks to `tokio::task::spawn_blocking`.
4. **Data Validation**: Utilize Serde's attributes (e.g. `#[serde(rename_all = "camelCase")]`) and validations inside your handlers to guarantee payload safety.
5. **Ownership and Borrowing**: Prefer passing references (`&T`) instead of cloning types (`.clone()`) unless ownership is strictly required by the compiler.
