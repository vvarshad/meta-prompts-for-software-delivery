# Go Service Stack Snippet

Use this snippet in your custom `AGENTS.md` to define standard commands and rules for Go microservices.

## Technical Stack
- **Language**: Go 1.18+ (utilizing generics)
- **Router**: chi, gin, or fiber
- **Linter**: golangci-lint
- **SQL / ORM**: pgx, sqlx, or gorm
- **Testing**: standard `testing` library with testify

## Standard Commands
- **Install Dependencies**: `go mod download`
- **Run Locally**: `go run cmd/server/main.go`
- **Lint Code**: `golangci-lint run`
- **Run Tests**: `go test -v -race ./...`
- **Test Coverage**: `go test -coverprofile=coverage.out ./... && go tool cover -html=coverage.out`

## Architectural Directory Structure
Following standard Go project layouts:
```
├── cmd/
│   └── server/
│       └── main.go          # Application entrypoint
├── internal/                # Private application and project code
│   ├── config/              # Configuration loading and structures
│   ├── database/            # DB connection initialization and migrations
│   ├── handlers/            # HTTP handlers/controllers (web interface)
│   ├── middleware/          # HTTP middleware (auth, recovery, logging)
│   ├── models/              # Domain entities
│   ├── repository/          # Database query logic (SQL execution)
│   └── service/             # Core business rules orchestration
├── pkg/                     # Public libraries (safe for import by other projects)
├── go.mod
├── go.sum
└── README.md
```

## Standard Development & Coding Rules
1. **Error Handling**: Return errors as the final return value from functions. Never ignore errors; explicitly log or handle them. Do not use panics for control flow.
2. **Context Propagation**: Always propagate `context.Context` through service, handler, and database layers for cancellation and timeouts.
3. **Implicit Interfaces**: Define interfaces in Go where they are *consumed* (caller-side), not where they are implemented, to avoid tight coupling.
4. **Panic Recovery**: Ensure all HTTP route handlers and background goroutines run inside a panic-recovery wrapper to prevent the service from crashing unexpectedly.
5. **Short Variables / Early Exit**: Keep function indentation minimal by returning early on errors or validation failures.
