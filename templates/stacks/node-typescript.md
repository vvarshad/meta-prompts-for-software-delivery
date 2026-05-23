# Node.js TypeScript Stack Snippet

Use this snippet in your custom `AGENTS.md` to define standard commands and rules for Node.js TypeScript projects (Express, NestJS, etc.).

## Technical Stack
- **Runtime/Language**: Node.js, TypeScript
- **Package Manager**: pnpm or npm
- **Linter & Formatter**: ESLint & Prettier
- **Testing**: Vitest or Jest
- **Transpiler**: tsx or ts-node

## Standard Commands
- **Install Dependencies**: `pnpm install`
- **Run Locally (Dev)**: `pnpm run dev`
- **Build Production**: `pnpm run build`
- **Lint Code**: `pnpm run lint`
- **Auto-format Code**: `pnpm run format`
- **Run Tests**: `pnpm run test`
- **Run Tests with Coverage**: `pnpm run test:cov`

## Architectural Directory Structure
```
├── src/
│   ├── config/              # Configuration files and environment schema
│   ├── controllers/         # HTTP request/response handlers
│   ├── middlewares/         # Express middlewares (auth, logging, error)
│   ├── models/              # Prisma models or DB schemas (Mongoose, TypeORM)
│   ├── services/            # Core business logic
│   ├── utils/               # Helper utilities and validators
│   ├── app.ts               # Express application initialization
│   └── index.ts             # App entry point
├── tests/
│   ├── integration/         # API integration tests
│   └── unit/                # Component unit tests
├── tsconfig.json
├── eslint.config.js
├── .prettierrc
└── README.md
```

## Standard Development & Coding Rules
1. **Strict Type Safety**: Avoid the `any` type at all costs. Utilize generics, unknown, or utility types (e.g. `Record`, `Partial`) instead.
2. **ES Modules**: Use ES Modules syntax (`import` / `export`) instead of CommonJS (`require`).
3. **Async/Await**: Prefer async/await over raw `.then().catch()` chains. Always wrap await statements in proper try/catch blocks or delegate to an async boundary handler.
4. **Structured Error Handling**: Throw custom errors that extend standard `Error` and contain HTTP status code attributes. Use a centralized error-handling middleware.
5. **Validation**: Validate external request payloads (e.g. body, query, params) using libraries like `zod` or `joi` at the middleware boundary.
