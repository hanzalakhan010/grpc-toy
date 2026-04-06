# gRPC Toy

Small Python gRPC toy project for learning the basics of:

- defining a service in Protocol Buffers
- generating Python gRPC stubs
- running a gRPC server
- calling that server from a client

This toy exposes a `UserService` with two RPCs:

- `CreateUser`: stores a user in an in-memory dictionary
- `GetUser`: fetches a user by `id`

## Project Structure

```text
grpc-toy/
├── client.py
├── server.py
├── pyproject.toml
└── proto/
    ├── user.proto
    ├── user_pb2.py
    └── user_pb2_grpc.py
```

## Requirements

- Python 3.11+
- `uv` installed

## Install Dependencies

```bash
uv sync
```

## Run the Server

Start the gRPC server on `localhost:50051`:

```bash
uv run python server.py
```

You should see:

```text
Server running on port 50051
```

## Run the Client

In a second terminal, run:

```bash
uv run python client.py
```

The client will:

1. create a user with `id=1` and `name="Hanzala"`
2. fetch the same user from the server

Example output:

```text
Created: id: 1
name: "Hanzala"

Fetched: id: 1
name: "Hanzala"
```

## Proto Definition

[`proto/user.proto`](/home/hanzalakhan/Desktop/grpc-toy/proto/user.proto) defines the service:

```proto
service UserService {
  rpc GetUser (UserRequest) returns (UserResponse);
  rpc CreateUser (CreateUserRequest) returns (UserResponse);
}
```

## Regenerate gRPC Files

If you change [`proto/user.proto`](/home/hanzalakhan/Desktop/grpc-toy/proto/user.proto), regenerate the Python files with:

```bash
uv run python -m grpc_tools.protoc \
  -I./proto \
  --python_out=./proto \
  --grpc_python_out=./proto \
  ./proto/user.proto
```

## Notes

- Data is stored only in memory, so restarting the server clears everything.
- The server currently uses an insecure local channel, which is fine for a toy/demo project.
- `GetUser` returns a gRPC `NOT_FOUND` status when the requested user does not exist.
