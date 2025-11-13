import os
import shutil

# --- 1. ตั้งค่า Path ---

# โฟลเดอร์ต้นทาง (คือที่ที่วางสคริปต์นี้)
SOURCE_DIR = os.getcwd() 

# ชื่อโฟลเดอร์ปลายทาง (ที่จะสร้างขึ้นใน SOURCE_DIR)
DEST_DIR_NAME = "_All_Files"
DEST_DIR = os.path.join(SOURCE_DIR, DEST_DIR_NAME)

# ชื่อสคริปต์ (เพื่อไม่ให้ย้ายตัวเอง)
try:
    SCRIPT_NAME = os.path.basename(__file__)
except NameError:
    SCRIPT_NAME = "flatten_folders.py" 

print(f"--- Flatten Subfolders ---")

# === [ส่วนที่แก้ไขตามคำขอ] ===
# ถามผู้ใช้เพื่อกำหนดโหมด DRY_RUN
choice = input("โหมดเริ่มต้นคือ 'ทดสอบ' (จะไม่ย้ายอะไร) \nคุณต้องการ 'ย้ายจริง' หรือไม่? (พิมพ์ 'y' เพื่อย้ายจริง / กดปุ่มอื่นเพื่อทดสอบ): ").strip().lower()

if choice == 'y':
    DRY_RUN = False
    print("!!! คำเตือน: โหมด [ย้ายจริง] ทำงาน !!!")
else:
    DRY_RUN = True
    print("เลือกโหมด [ทดสอบ] (ปลอดภัย)")
# === [จบส่วนที่แก้ไข] ===


# --- 2. สร้างโฟลเดอร์ปลายทาง ---
if not DRY_RUN:
    os.makedirs(DEST_DIR, exist_ok=True)

print(f"สแกนที่: {SOURCE_DIR}")
print(f"ย้ายไฟล์ไปที่: {DEST_DIR}")
print("-" * 30)

# --- 3. เริ่มสแกน (os.walk) ---
files_moved = 0
files_skipped = 0

# os.walk จะวนลูปในโฟลเดอร์ทั้งหมด
for dirpath, dirnames, filenames in os.walk(SOURCE_DIR):

    # --- 4. กรองโฟลเดอร์ ---
    
    # 1. ไม่ให้สคริปต์เดินเข้าไปในโฟลเดอร์ปลายทาง
    # (เราต้องแก้ dirnames "inplace" เพื่อบอก os.walk ว่าไม่ต้องเข้า)
    if DEST_DIR_NAME in dirnames:
        dirnames.remove(DEST_DIR_NAME)
        
    # 2. **(โจทย์หลัก)** ข้ามไฟล์ในโฟลเดอร์หลัก (Root)
    # เราจะทำงานเฉพาะเมื่อ dirpath ไม่ใช่ SOURCE_DIR
    if dirpath == SOURCE_DIR:
        print(f"Skipping root folder (ไม่ยุ่งกับไฟล์ในนี้)...")
        continue

    # --- 5. ถ้าอยู่ในโฟลเดอร์ย่อย -> เริ่มย้าย ---
    for filename in filenames:
        
        # 3. ข้ามตัวสคริปต์เอง (ถ้าเผลอไปอยู่ในโฟลเดอร์ย่อย)
        if filename == SCRIPT_NAME:
            continue
            
        source_path = os.path.join(dirpath, filename)
        dest_path = os.path.join(DEST_DIR, filename)

        # --- 6. จัดการไฟล์ชื่อซ้ำ (สำคัญ!) ---
        if os.path.exists(dest_path):
            # ถ้าไฟล์ชื่อนี้มีอยู่แล้วที่ปลายทาง ให้เปลี่ยนชื่อ
            name, ext = os.path.splitext(filename)
            count = 1
            new_filename = f"{name}_{count}{ext}"
            new_dest_path = os.path.join(DEST_DIR, new_filename)
            
            # วนหาชื่อใหม่ที่ไม่ซ้ำ
            while os.path.exists(new_dest_path):
                count += 1
                new_filename = f"{name}_{count}{ext}"
                new_dest_path = os.path.join(DEST_DIR, new_filename)
                
            dest_path = new_dest_path # อัปเดต Path ปลายทาง
            print(f"  Warning: '{filename}' ซ้ำ! เปลี่ยนชื่อเป็น '{new_filename}'")

        # --- 7. แสดงผล/ย้ายไฟล์ ---
        print(f"[{'DRY RUN' if DRY_RUN else 'MOVING'}]")
        print(f"  From: {source_path}")
        print(f"  To:   {dest_path}")
        
        if not DRY_RUN:
            try:
                shutil.move(source_path, dest_path)
                files_moved += 1
            except Exception as e:
                print(f"  !! ERROR: ไม่สามารถย้ายได้: {e}")
                files_skipped += 1
        else:
            files_moved += 1 # นับไฟล์ที่จะย้าย (ในโหมดทดสอบ)

print("-" * 30)
if DRY_RUN:
    print(f"✅ ทดสอบเสร็จสิ้น (พบ {files_moved} ไฟล์ที่จะย้าย)")
    print("ยังไม่มีอะไรถูกย้าย (หากต้องการย้ายจริง ให้รันใหม่และพิมพ์ 'y')")
else:
    print(f"✅ ย้ายไฟล์ทั้งหมด {files_moved} ไฟล์ เรียบร้อย!")
    print(f"(ข้าม/Error {files_skipped} ไฟล์)")