import socket
import os
import subprocess

BUFFER_SIZE = 4096
PORT = 5000
SERVER_FOLDER = "file_transfer"

def open_folder(file_path):
    # باز کردن مسیر فایل در ویندوز
    folder = os.path.abspath(os.path.dirname(file_path))
    subprocess.Popen(f'explorer "{folder}"')

# ... (تعریف BUFFER_SIZE, PORT و SERVER_FOLDER همان قبلی)

def run_server():
    HOST = '0.0.0.0'
    os.makedirs(SERVER_FOLDER, exist_ok=True)
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"📡 Server listening on port {PORT}...")
        
        while True:
            print("\n⏳ Waiting for connection...")
            conn, addr = s.accept()
            with conn:
                print(f"✅ Connection established from: {addr}")
                
                # دریافت نام فایل
                filename_size = int.from_bytes(conn.recv(4), 'big')
                filename = conn.recv(filename_size).decode()
                save_path = os.path.join(SERVER_FOLDER, filename)
                
                # بررسی وجود فایل و ارسال پاسخ به کلاینت
                if os.path.exists(save_path):
                    conn.send(b'EXISTS')
                else:
                    conn.send(b'OK')
                
                # دریافت پاسخ کلاینت برای ادامه یا نه
                response = conn.recv(2).decode().lower()
                if response != 'y':
                    print(f"❌ Client canceled sending {filename}")
                    continue
                
                print(f"📁 Receiving file: {filename}")
                file_size = int.from_bytes(conn.recv(8), 'big')
                received = 0
                
                with open(save_path, 'wb') as f:
                    while received < file_size:
                        data = conn.recv(min(BUFFER_SIZE, file_size - received))
                        if not data:
                            break
                        f.write(data)
                        received += len(data)
                        percent = (received / file_size) * 100
                        print(f"\rProgress: {percent:.2f}%", end='')
                print(f"\n✅ File received and saved as: {save_path}")
                open_folder(save_path)
                print("\n📌 Server is ready for the next file...")

def run_client():
    server_ip = input("Enter server IP: ")

    while True:
        file_path = input("Enter file path to send (or type 'exit' to quit): ")
        if file_path.lower() == 'exit':
            print("Exiting client...")
            break

        if not os.path.exists(file_path):
            print(f"❌ File not found: {file_path}")
            continue

        file_size = os.path.getsize(file_path)
        filename = os.path.basename(file_path)

        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.connect((server_ip, PORT))
                
                # ارسال نام فایل
                s.send(len(filename.encode()).to_bytes(4, 'big'))
                s.send(filename.encode())
                
                # دریافت پاسخ سرور
                server_response = s.recv(6).decode()
                if server_response == "EXISTS":
                    overwrite = input(f"{filename} exists on server. Overwrite? (y/n): ").lower()
                    s.send(overwrite.encode())
                    if overwrite != 'y':
                        print("Skipping file...")
                        continue
                else:
                    s.send(b'y')  # فایل وجود ندارد، ادامه
                
                # ارسال طول فایل
                s.send(file_size.to_bytes(8, 'big'))
                
                print(f"🚀 Sending file: {filename}")
                sent = 0
                with open(file_path, 'rb') as f:
                    while sent < file_size:
                        data = f.read(BUFFER_SIZE)
                        if not data:
                            break
                        s.sendall(data)
                        sent += len(data)
                        percent = (sent / file_size) * 100
                        print(f"\rProgress: {percent:.2f}%", end='')
                print("\n✅ File sent successfully!\n")
        except Exception as e:
            print(f"\n⚠️ Error: {e}")

def main():
    while True:
        print("\n" + "="*50)
        print("File Transfer Program")
        print("Author: vahidzahani.ir")
        print("="*50)
        print("1 - Server (Receive files)")
        print("2 - Client (Send files)")
        print("3 - Exit")
        choice = input("Enter choice (1, 2 or 3): ")

        if choice == '1':
            run_server()
        elif choice == '2':
            run_client()
        elif choice == '3':
            print("Exiting program...")
            break
        else:
            print("❌ Invalid choice! Please enter 1, 2 or 3.")

if __name__ == "__main__":
    main()
