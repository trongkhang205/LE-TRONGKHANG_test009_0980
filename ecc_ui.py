import tkinter as tk
from tkinter import messagebox
import hashlib

# --- Mô phỏng thuật toán ECC đơn giản để tính toán mã hóa ---
def simulate_ecc_encrypt(msg, key):
    try:
        # Sử dụng mã băm private key để tạo điểm dịch chuyển đại số
        hash_val = int(hashlib.sha256(key.encode()).hexdigest(), 16) % 26
    except Exception:
        return "Lỗi: Khóa private key không hợp lệ!"
        
    encrypted = ""
    for char in msg:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            encrypted += chr((ord(char) - start + hash_val) % 26 + start)
        else:
            encrypted += char
    return encrypted

def simulate_ecc_decrypt(cipher, key):
    try:
        hash_val = int(hashlib.sha256(key.encode()).hexdigest(), 16) % 26
    except Exception:
        return "Lỗi: Khóa private key không hợp lệ!"
        
    decrypted = ""
    for char in cipher:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            decrypted += chr((ord(char) - start - hash_val) % 26 + start)
        else:
            decrypted += char
    return decrypted

# --- Xử lý sự kiện nút bấm giao diện ---
def process_ecc_encrypt():
    key = entry_ecc_key.get().strip()
    text = entry_ecc_input.get("1.0", tk.END).strip()
    if not key or not text:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ Private Key và Dữ liệu văn bản thô!")
        return
    res = simulate_ecc_encrypt(text, key)
    lblResult.delete("1.0", tk.END)
    lblResult.insert(tk.END, res)

def process_ecc_decrypt():
    key = entry_ecc_key.get().strip()
    text = entry_ecc_input.get("1.0", tk.END).strip()
    if not key or not text:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ Private Key và Dữ liệu bản mã!")
        return
    res = simulate_ecc_decrypt(text, key)
    lblResult.delete("1.0", tk.END)
    lblResult.insert(tk.END, res)

# --- Khởi tạo cấu trúc giao diện ứng dụng ---
root = tk.Tk()
root.title("ECC Cipher UI - Lê Trọng Khang")
root.geometry("520x460")
root.resizable(False, False)

tk.Label(root, text="MÃ HÓA ĐƯỜNG CONG ELLIPTIC (ECC)", font=("Arial", 13, "bold"), fg="#2c3e50").pack(pady=12)

tk.Label(root, text="Nhập Private Key ECC (Chuỗi ký tự hoặc Số):", font=("Arial", 10, "bold")).pack(anchor="w", padx=25)
entry_ecc_key = tk.Entry(root, font=("Arial", 11), bd=2, relief="groove")
entry_ecc_key.pack(fill="x", padx=25, pady=6)

tk.Label(root, text="Nhập dữ liệu văn bản xử lý:", font=("Arial", 10, "bold")).pack(anchor="w", padx=25)
entry_ecc_input = tk.Text(root, height=4, font=("Arial", 10), bd=2, relief="groove")
entry_ecc_input.pack(fill="x", padx=25, pady=6)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=12)
tk.Button(frame_btn, text="ECC Encrypt", command=process_ecc_encrypt, bg="#e74c3c", fg="white", font=("Arial", 10, "bold"), width=13, cursor="hand2").pack(side=tk.LEFT, padx=15)
tk.Button(frame_btn, text="ECC Decrypt", command=process_ecc_decrypt, bg="#f39c12", fg="white", font=("Arial", 10, "bold"), width=13, cursor="hand2").pack(side=tk.LEFT, padx=15)

tk.Label(root, text="Kết quả hiển thị đầu ra (lblResult):", font=("Arial", 10, "bold")).pack(anchor="w", padx=25)
lblResult = tk.Text(root, height=4, font=("Arial", 10, "bold"), bg="#f5f6fa", fg="#27ae60", bd=2, relief="sunken")
lblResult.pack(fill="x", padx=25, pady=6)

root.mainloop()