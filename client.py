import grpc
from proto import user_pb2
from proto import user_pb2_grpc


def run():
    channel = grpc.insecure_channel("localhost:50051")
    client = user_pb2_grpc.UserServiceStub(channel)

    # Create user
    res1 = client.CreateUser(
        user_pb2.CreateUserRequest(id=1, name="Hanzala")
    )
    print("Created:", res1)

    # Get user
    res2 = client.GetUser(user_pb2.UserRequest(id=1))
    print("Fetched:", res2)


if __name__ == "__main__":
    run()