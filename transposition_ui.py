import tkinter as tk
from tkinter import messagebox
import math

# --- Thuật toán mã hóa Transposition (Columnar) ---
def encrypt_transposition(key, text):
    try:
        k = int(key)
    except ValueError:
        return "Lỗi: Khóa phải là một số nguyên!"
    
    ciphertext = [''] * k
    for col in range(k):
        pointer = col
        while pointer < len(text):
            ciphertext[col] += text[pointer]
            pointer += k
    return ''.join(ciphertext)

def decrypt_transposition(key, text):
    try:
        k = int(key)
    except ValueError:
        return "Lỗi: Khóa phải là một số nguyên!"
    
    num_cols = math.ceil(len(text) / k)
    num_rows = k
    num_shaded_boxes = (num_cols * num_rows) - len(text)
    
    plaintext = [''] * num_cols
    col = 0
    row = 0
    
    for symbol in text:
        plaintext[col] += symbol
        col += 1
        if (col == num_cols) or (col == num_cols - 1 and row >= num_rows - num_shaded_boxes):
            col = 0
            row += 1
    return ''.join(plaintext)

# --- Xử lý sự kiện nút bấm giao diện ---
def process_encrypt():
    key = entry_key.get().strip()
    text = entry_input.get("1.0", tk.END).strip()
    if not key or not text:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ Khóa và Dữ liệu văn bản!")
        return
    res = encrypt_transposition(key, text)
    lblResult.delete("1.0", tk.END)
    lblResult.insert(tk.END, res)

def process_decrypt():
    key = entry_key.get().strip()
    text = entry_input.get("1.0", tk.END).strip()
    if not key or not text:
        messagebox.showwarning("Cảnh báo", "Vui lòng nhập đầy đủ Khóa và Dữ liệu bản mã!")
        return
    res = decrypt_transposition(key, text)
    lblResult.delete("1.0", tk.END)
    lblResult.insert(tk.END, res)

# --- Khởi tạo cấu trúc giao diện ứng dụng ---
root = tk.Tk()
root.title("Transposition Cipher UI - Lê Trọng Khang")
root.geometry("520x460")
root.resizable(False, False)

tk.Label(root, text="MÃ HÓA HOÁN VỊ (TRANSPOSITION)", font=("Arial", 13, "bold"), fg="#1a252f").pack(pady=12)

tk.Label(root, text="Nhập Khóa mật mã (Số nguyên):", font=("Arial", 10, "bold")).pack(anchor="w", padx=25)
entry_key = tk.Entry(root, font=("Arial", 11), bd=2, relief="groove")
entry_key.pack(fill="x", padx=25, pady=6)

tk.Label(root, text="Nhập dữ liệu văn bản xử lý:", font=("Arial", 10, "bold")).pack(anchor="w", padx=25)
entry_input = tk.Text(root, height=4, font=("Arial", 10), bd=2, relief="groove")
entry_input.pack(fill="x", padx=25, pady=6)

frame_btn = tk.Frame(root)
frame_btn.pack(pady=12)
tk.Button(frame_btn, text="Mã hóa UI", command=process_encrypt, bg="#27ae60", fg="white", font=("Arial", 10, "bold"), width=13, cursor="hand2").pack(side=tk.LEFT, padx=15)
tk.Button(frame_btn, text="Giải mã UI", command=process_decrypt, bg="#2980b9", fg="white", font=("Arial", 10, "bold"), width=13, cursor="hand2").pack(side=tk.LEFT, padx=15)

tk.Label(root, text="Kết quả hiển thị đầu ra (lblResult):", font=("Arial", 10, "bold")).pack(anchor="w", padx=25)
lblResult = tk.Text(root, height=4, font=("Arial", 10, "bold"), bg="#f5f6fa", fg="#c0392b", bd=2, relief="sunken")
lblResult.pack(fill="x", padx=25, pady=6)

root.mainloop()