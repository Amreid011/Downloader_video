
import os
import threading
from tkinter import *
from tkinter import ttk, messagebox
from yt_dlp import YoutubeDL

# Colors
BG_COLOR = "#1e1e2e"
BTN_COLOR = "#7f5af0"
TEXT_COLOR = "#fffffe"
ENTRY_BG = "#2a2a40"
ACCENT = "#2cb67d"

# Download function
def download_video():
    url = url_entry.get().strip()
    quality = quality_var.get()
    folder = "downloads"

    if not url:
        messagebox.showwarning("⚠️ Warning", "Please enter a YouTube video URL.")
        return

    os.makedirs(folder, exist_ok=True)
    download_btn.config(state=DISABLED, text="⏳ Downloading...")
    progress_bar.start()

    def run_download():
        try:
            ydl_opts = {
                'outtmpl': os.path.join(folder, '%(title)s.%(ext)s'),
                'format': f'bestvideo[height<={quality}]+bestaudio/best[height<={quality}]',
                'merge_output_format': 'mp4',
                'noplaylist': True,
                'quiet': True,
            }
            with YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                messagebox.showinfo("✅ Success", f"Video downloaded successfully:\n{info['title']}")
        except Exception as e:
            messagebox.showerror("❌ Error", f"An error occurred while downloading:\n{e}")
        finally:
            download_btn.config(state=NORMAL, text="⬇️ Download")
            progress_bar.stop()

    threading.Thread(target=run_download).start()

# Main window
root = Tk()
root.title("🎬 Amr's YouTube Downloader")
root.geometry("500x350")
root.config(bg=BG_COLOR)
root.resizable(False, False)

# Title
title_label = Label(root, text="🎬 Amr's YouTube Downloader", font=("Poppins", 16, "bold"), bg=BG_COLOR, fg=ACCENT)
title_label.pack(pady=15)

# URL input
url_label = Label(root, text="Video URL:", font=("Poppins", 12), bg=BG_COLOR, fg=TEXT_COLOR)
url_label.pack(pady=(10, 5))

url_entry = Entry(root, font=("Poppins", 12), bg=ENTRY_BG, fg=TEXT_COLOR, insertbackground=TEXT_COLOR, width=45, bd=0)
url_entry.pack(ipady=6)

# Quality selector
quality_label = Label(root, text="Select Quality:", font=("Poppins", 12), bg=BG_COLOR, fg=TEXT_COLOR)
quality_label.pack(pady=(15, 5))

quality_var = StringVar(value="720")
quality_menu = ttk.Combobox(root, textvariable=quality_var, values=["144", "240", "360", "480", "720", "1080"], width=10, state="readonly")
quality_menu.pack()

# Download button
download_btn = Button(root, text="⬇️ Download", font=("Poppins", 13, "bold"), bg=BTN_COLOR, fg="white", bd=0, padx=20, pady=10, cursor="hand2", command=download_video, activebackground=ACCENT)
download_btn.pack(pady=25)

# Progress bar
progress_bar = ttk.Progressbar(root, mode="indeterminate", length=300)
progress_bar.pack(pady=10)

# Footer
footer = Label(root, text="By Amr 💚", font=("Poppins", 10, "italic"), bg=BG_COLOR, fg="#94a1b2")
footer.pack(side=BOTTOM, pady=5)

root.mainloop()

