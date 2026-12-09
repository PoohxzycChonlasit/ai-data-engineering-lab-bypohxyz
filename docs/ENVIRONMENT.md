# สภาพแวดล้อมและการเปิด-ปิด Runtime (Environment & Runtime Handover Guide)

อัปเดตล่าสุด: `2026-12-09` (ติดตั้งและทดสอบจริงแบบ isolated บน Drive `F:` ไม่แก้ global PATH และไม่ลงทะเบียน Windows Service ถาวร)

## 1. รายการ Runtime ที่ติดตั้งและยืนยันแล้ว (VERIFIED)

| Runtime | เวอร์ชันที่ตรวจพบ | ตำแหน่งติดตั้ง (Isolated บน Drive F:) | สิทธิ์ / แหล่งที่มา |
|---|---|---|---|
| **Python** | `3.12.10` | `py -3.12` + `.venv\Scripts\python.exe` | PSF License (Official) |
| **PySpark** | `3.5.5` (`py4j 0.10.9.7`, `numpy 2.5.5`, `setuptools 84.2.1`) | `F:\Projects\ai-data-engineering-lab\.venv` | Apache-2.0 (PyPI Official) |
| **Java JDK (Portable)** | `OpenJDK 17.0.21.1+2` (Eclipse Temurin LTS) | `F:\Projects\ai-data-engineering-lab\.runtimes\jdk17\jdk-17.0.21.1+2` | GPLv2+CE (Adoptium Official) |
| **MySQL Community Server (Portable)** | `8.4.11` LTS (`Win64 x86_64`) | `F:\Projects\ai-data-engineering-lab\.runtimes\mysql84\mysql-8.4.11-winx64` | GPL (MySQL Official CDN) |
| **MySQL Training Data** | `lab_training` (`127.0.0.1:3306`) | `F:\Projects\ai-data-engineering-lab\.runtimes\mysql84_data` | เฉพาะเครื่องนี้ (Excluded จาก Git) |
| **VS Code / Git** | VS Code `1.149.0`, Git `2.55.0` | System | พร้อมใช้งาน |

> **ความปลอดภัย & Git Isolation**: โฟลเดอร์ `.venv/` และ `.runtimes/` ถูกระบุใน `.gitignore` แล้ว ไม่มีไฟล์ binary, data directory หรือรหัสผ่านหลุดเข้า Git

---

## 2. วิธีเปิดใช้งาน PySpark ใน VS Code Terminal (Session-Local)

ทุกครั้งที่เปิด Terminal ใหม่สำหรับเรียน **L06–L09** ให้รันคำสั่ง 4 บรรทัดนี้ (มีผลเฉพาะหน้าต่าง Terminal นั้น ไม่แก้ global environment):

```powershell
$env:JAVA_HOME = "F:\Projects\ai-data-engineering-lab\.runtimes\jdk17\jdk-17.0.21.1+2"
$env:PATH = "$env:JAVA_HOME\bin;$env:PATH"
$env:PYSPARK_PYTHON = "F:\Projects\ai-data-engineering-lab\.venv\Scripts\python.exe"
$env:PYSPARK_DRIVER_PYTHON = "F:\Projects\ai-data-engineering-lab\.venv\Scripts\python.exe"
```

จากนั้นรันตัวอย่างและตรวจคำตอบด้วย Python ใน `.venv`:
```powershell
.\.venv\Scripts\python.exe -B levels/L06/example.py
.\.venv\Scripts\python.exe -B check.py L06
```

---

## 3. วิธีเปิด-ปิด MySQL 8.4.11 LTS (Local Training Only — `127.0.0.1:3306`)

### เปิด MySQL Server ชั่วคราว (ผูกเฉพาะ `127.0.0.1`)
```powershell
$mysqlBin = "F:\Projects\ai-data-engineering-lab\.runtimes\mysql84\mysql-8.4.11-winx64\bin"
Start-Process -FilePath "$mysqlBin\mysqld.exe" -ArgumentList "--datadir=`"F:\Projects\ai-data-engineering-lab\.runtimes\mysql84_data`"","--bind-address=127.0.0.1","--port=3306","--mysqlx=0" -WindowStyle Hidden
```

### เชื่อมต่อด้วยบัญชีฝึกอบรมที่จำกัดสิทธิ์ (`lab_user` บน `lab_training` เท่านั้น)
```powershell
& "$mysqlBin\mysql.exe" -h 127.0.0.1 -P 3306 -u lab_user -p lab_training
# กรอกรหัสผ่านฝึกอบรมในเครื่องที่คุณตั้งไว้สำหรับบัญชี lab_user (ห้ามใช้กับ production และไม่เก็บรหัสผ่านใน Git)
```

### ปิด MySQL Server เมื่อเลิกเรียน (Shutdown)
```powershell
& "$mysqlBin\mysqladmin.exe" -h 127.0.0.1 -P 3306 -u root shutdown
```

---

## 4. วิธีลบออกทั้งหมด (Rollback)
เนื่องจากเป็นการติดตั้งแบบ portable 100% หากต้องการถอนการติดตั้งเพียงปิด MySQL แล้วลบโฟลเดอร์ `.venv` และ `.runtimes` ออกเท่านั้น ระบบ Windows และโปรเจกต์อื่นจะไม่ได้รับผลกระทบใด ๆ
