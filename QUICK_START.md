# Quick Start Guide - YouTube Scraper

## Cara Termudah: Gunakan Helper Script

### Opsi 1: Setup untuk Sesi Ini Saja (Temporary)

**PowerShell:**
```powershell
cd scraper
. .\setup_env.ps1
python main.py --platform youtube --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

**Command Prompt:**
```cmd
cd scraper
setup_env.bat
python main.py --platform youtube --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

### Opsi 2: Setup Permanen (Recommended)

**PowerShell:**
```powershell
cd scraper
.\setup_permanent.ps1
# Restart terminal setelah ini
```

**Command Prompt:**
```cmd
cd scraper
setup_permanent.bat
# Restart terminal setelah ini
```

Setelah restart, Anda bisa langsung menjalankan:
```bash
python main.py --platform youtube --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

### Opsi 3: Langsung Run dengan Script (Paling Mudah)

**PowerShell:**
```powershell
cd scraper
.\run_youtube.ps1 --url "https://www.youtube.com/watch?v=PLaEetC6-2A" --limit 200
```

**Command Prompt:**
```cmd
cd scraper
run_youtube.bat "https://www.youtube.com/watch?v=PLaEetC6-2A" 200
```

## Manual Setup (Jika Perlu)

**PowerShell:**
```powershell
$env:YOUTUBE_API_KEY="AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M"
$env:DISABLE_SSL_VERIFY="1"
```

**Command Prompt:**
```cmd
set YOUTUBE_API_KEY=AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M
set DISABLE_SSL_VERIFY=1
```

## Environment Variables yang Diset

- **YOUTUBE_API_KEY**: `AIzaSyCedQn96Z8vCTY4Enr6Pt3wG6YqGLZSa1M`
- **DISABLE_SSL_VERIFY**: `1` (untuk mengatasi SSL certificate error di jaringan korporat)

## Troubleshooting

### "Environment variable not set"
- Pastikan Anda menjalankan setup script di terminal yang sama
- Atau gunakan `run_youtube.ps1` / `run_youtube.bat` yang otomatis set variables

### "SSL certificate error"
- Pastikan `DISABLE_SSL_VERIFY=1` sudah diset
- Atau gunakan helper scripts yang sudah include SSL fix

### "API quota exceeded"
- Check quota di Google Cloud Console
- Free tier: 10,000 units per hari
- Setiap request comment = 1 unit

