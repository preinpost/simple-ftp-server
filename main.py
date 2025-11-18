import dotenv
import os
from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

def main():
    
    dotenv.load_dotenv()
    
    

    authorizer = DummyAuthorizer()
    
    # 사용자 추가 (사용자명, 비밀번호, 홈디렉토리, 권한)
    user_id = os.getenv("FTP_USER_ID")
    password = os.getenv("FTP_PASSWORD")
    file_path = os.getenv("FTP_FILE_PATH")
    port = os.getenv("FTP_PORT", "21")
    
    if not all([user_id, password, file_path]):
        raise ValueError("FTP_USER_ID, FTP_PASSWORD, and FTP_FILE_PATH must be set in the environment variables.")
    
    
    permission = "elradfmw"

    authorizer.add_user(user_id, password, file_path, perm=permission)

    handler = FTPHandler
    handler.authorizer = authorizer

    server = FTPServer(("0.0.0.0", port), handler)
    server.serve_forever()


if __name__ == "__main__":
    main()
