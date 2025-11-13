import os
import matplotlib.pyplot as plt

# --- File type categories ---
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx", ".rtf", ".odt"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp", ".tiff", ".ico"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi", ".flv", ".wmv", ".webm", ".m4v", ".3gp"],
    "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma", ".aiff"],
    "Archives": [".zip", ".rar", ".tar", ".gz", ".7z", ".bz2", ".xz"],
    "Programs": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"],
    "Code": [".py", ".java", ".cpp", ".c", ".html", ".css", ".js", ".php", ".json", ".xml"],
    "Spreadsheets": [".csv", ".xls", ".xlsx", ".ods"],
    "Presentations": [".ppt", ".pptx", ".key", ".odp"],
}

def get_file_type_counts(target_folder):
    type_counts = {cat: 0 for cat in FILE_CATEGORIES}
    type_counts["Others"] = 0

    for filename in os.listdir(target_folder):
        file_path = os.path.join(target_folder, filename)
        if os.path.isdir(file_path) or filename.startswith('.'):
            continue
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        matched = False
        for cat, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                type_counts[cat] += 1
                matched = True
                break
        if not matched:
            type_counts["Others"] += 1
    return type_counts

def plot_pie_chart(type_counts):
    labels = []
    sizes = []
    for cat, count in type_counts.items():
        if count > 0:
            labels.append(cat)
            sizes.append(count)
    plt.figure(figsize=(8,8))
    plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title("Distribution of File Types in Folder")
    plt.axis('equal')
    plt.show()


target_folder = input("Enter the path to the folder: ").strip()
type_counts = get_file_type_counts(target_folder)
print("File type counts:")
for k, v in type_counts.items():
    print(f"{k}: {v}")
plot_pie_chart(type_counts)