import tkinter as tk
from tkinter import filedialog
import fitz
from PIL import Image, ImageTk
import pyttsx3
import threading

engine = pyttsx3.init()

pdf_doc = None
current_page = 0
reading = False

def upload_pdf():
    global pdf_doc, current_page
    file_path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    
    if file_path:
        pdf_doc = fitz.open(file_path)
        current_page = 0
        show_page(current_page)
        status_label.config(text="PDF Loaded")

def show_page(page_number):
    page = pdf_doc.load_page(page_number)
    pix = page.get_pixmap()

    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    img = img.resize((500, 650))

    img_tk = ImageTk.PhotoImage(img)

    pdf_label.config(image=img_tk)
    pdf_label.image = img_tk

def read_pdf():
    global reading
    if not pdf_doc:
        status_label.config(text="Upload a PDF first")
        return

    reading = True
    thread = threading.Thread(target=read_pages)
    thread.start()

def read_pages():
    global current_page, reading

    while current_page < len(pdf_doc) and reading:
        page = pdf_doc.load_page(current_page)
        text = page.get_text()

        show_page(current_page)

        engine.say(text)
        engine.runAndWait()

        current_page += 1

def stop_reading():
    global reading
    reading = False
    engine.stop()
    status_label.config(text="Stopped")

window = tk.Tk()
window.title("AI PDF Reader")
window.geometry("700x750")
window.configure(bg="#1e1e1e")

title = tk.Label(
    window,
    text="AI PDF Audiobook Reader",
    font=("Arial",18,"bold"),
    bg="#1e1e1e",
    fg="white"
)
title.pack(pady=10)

pdf_label = tk.Label(window,bg="#1e1e1e")
pdf_label.pack()

btn_frame = tk.Frame(window,bg="#1e1e1e")
btn_frame.pack(pady=10)

upload_btn = tk.Button(btn_frame,text="Upload PDF",command=upload_pdf,width=15)
upload_btn.grid(row=0,column=0,padx=10)

read_btn = tk.Button(btn_frame,text="Read",command=read_pdf,width=15)
read_btn.grid(row=0,column=1,padx=10)

stop_btn = tk.Button(btn_frame,text="Stop",command=stop_reading,width=15)
stop_btn.grid(row=0,column=2,padx=10)

status_label = tk.Label(window,text="No PDF Loaded",bg="#1e1e1e",fg="white")
status_label.pack(pady=10)

window.mainloop()