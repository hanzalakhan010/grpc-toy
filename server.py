import grpc
from concurrent import futures

from proto import user_pb2
from proto import user_pb2_grpc


# 🧠 Fake DB (in-memory)
DB = {}


class UserService(user_pb2_grpc.UserServiceServicer):

    def GetUser(self, request, context):
        user = DB.get(request.id)

        if not user:
            context.set_details("User not found")
            context.set_code(grpc.StatusCode.NOT_FOUND)
            return user_pb2.UserResponse()

        return user_pb2.UserResponse(id=request.id, name=user)


    def CreateUser(self, request, context):
        DB[request.id] = request.name
        return user_pb2.UserResponse(id=request.id, name=request.name)


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)

    server.add_insecure_port("[::]:50051")
    server.start()

    print("🚀 Server running on port 50051")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()