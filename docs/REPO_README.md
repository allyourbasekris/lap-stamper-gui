# LPA Certified Copy Stamper

**Automated PDF certification tool for Lasting Power of Attorney documents**

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-green.svg)
![Platform](https://img.shields.io/badge/platform-Windows-lightgrey.svg)
![License](https://img.shields.io/badge/license-Proprietary-red.svg)

---

## 📖 Overview

A Python-based CLI tool that automatically adds solicitor certification stamps to every page of scanned Lasting Power of Attorney (LPA) PDFs. Designed for BHP Law to streamline the certified copy workflow.

### Key Features

- ✅ **GUI application** — Clean Tkinter desktop app with file picker and progress bar
- ✅ **MSI packaging** — Built-in WiX v4 pipeline for Intune / SCCM deployment
- ✅ **Automated stamping** - No more manual stamping of each page
- ✅ **Smart positioning** - Bottom right corner, avoids OPG official stamp
- ✅ **White background** - Ensures readability over any scanned content
- ✅ **Auto-date** - Pre-populates today's date
- ✅ **Multi-office support** - 4 BHP Law office locations
- ✅ **Last page detection** - Applies extended certification text
- ✅ **Professional output** - Clean, consistent, ready for wet-ink signature

### Time Savings

| Task | Manual | Automated |
|------|--------|-----------|
| **Per LPA (20 pages)** | 10-15 minutes | 30 seconds |
| **Per week (20 LPAs)** | 3-5 hours | 10 minutes |
| **Time saved** | - | **95%** ⏱️ |

---

## 🚀 Quick Start

### For End Users

1. **Launch the wizard:**
   ```batch
   stamp_lpa.bat
   ```

2. **Follow the 4-step wizard** to certify your LPA

`stamp_lpa.bat` handles Python installation, virtual environment creation, and dependency installation automatically on first run.

### For Developers

```bash
# Clone the repository
git clone <repository-url>
cd lpa-certified-copy-stamper

# Create virtual environment
python -m venv app/.venv
app/.venv/Scripts/activate

# Install dependencies
pip install -r app/requirements.txt

# Run the tool
python app/pdf_stamper.py input.pdf --fee-earner "John Smith" --office darlington
```

---

## 📁 Repository Structure

```
lpa-certified-copy-stamper/
├── stamp_lpa.bat              # Windows launcher (wizard + CLI passthrough)
├── gui.py                     # Desktop GUI entry point
├── README_LPA_Stamper.md      # User documentation
├── QUICKSTART.md              # Quick start guide
├── INSTALL.md                 # Installation guide
├── build/                       # MSI build files (WiX + PyInstaller)
│   ├── bundle.spec
│   ├── Product.wxs
│   └── build_msi.bat
├── app/                         # Application code
│   ├── pdf_stamper.py
│   ├── gui.py                   # Tkinter desktop app
│   ├── config.py
│   ├── config.json
│   └── requirements.txt
└── docs/                        # Documentation
    ├── CONFIG.md
    ├── REPO_README.md
    └── LICENSE
```

---

## 💻 Usage Examples

### Desktop GUI
```batch
python gui.py
```

### Interactive Wizard (Legacy)
```batch
stamp_lpa.bat
```

### Command Line
```batch
# Basic usage
stamp_lpa.bat client_lpa.pdf --office darlington

# All options
stamp_lpa.bat client_lpa.pdf \
    --fee-earner "Jane Doe" \
    --office newcastle \
    --date "29/04/2026" \
    -o certified_copy.pdf

# Adjust scale for more space
stamp_lpa.bat client_lpa.pdf --office darlington --scale 0.85
```

### Build MSI locally
```cmd
build\build_msi.bat
```

---

## 🏢 Office Locations

| Office | Address |
|--------|---------|
| **Darlington** | BHP Law, Westgate House, Faverdale, Darlington, DL3 0PZ |
| **Durham** | BHP Law, Aire House, Mandale Business Park, Belmont, Durham, DH1 1TH |
| **Newcastle** | BHP Law, Suite 307, Collingwood Buildings, 38 Collingwood Street, Newcastle upon Tyne, NE1 1JF |
| **Tynemouth** | BHP Law, 39 Percy Park Road, Tynemouth, North Shields, NE30 4LR |

---

## 🔧 Technical Details

### How It Works

1. **Scale** the original PDF to 90% (pinned top-left)
2. **Create** a white background box in the bottom right corner
3. **Apply** certification text with auto-populated date
4. **Preserve** all original content without overlap
5. **Output** a new PDF with `_certified` suffix

### Dependencies

- **Python 3.10+**
- **PyMuPDF** (fitz) - PDF manipulation
- **Click** - Command-line interface
- **Tkinter** - GUI (bundled with Python on Windows)

### System Requirements

- Windows 10/11
- Python 3.10 or later
- 500 MB disk space
- 2 GB RAM minimum

---

## 📝 Certification Text Format

### Standard Pages
```
I, [Fee Earner], Solicitor, of [Office Address], certify that this is a true 
and complete copy of the corresponding page of the original Lasting Power of 
Attorney. Signed ...................................... Dated: DD/MM/YYYY
```

### Last Page
```
I, [Fee Earner], Solicitor, of [Office Address], certify that this is a true 
and complete copy of the corresponding page of the original Lasting Power of 
Attorney and I further certify that this is a true and complete copy of the 
Lasting Power of Attorney. Signed ...................................... 
Dated: DD/MM/YYYY
```

---

## 🧪 Testing

### Build MSI with GitHub Actions
Push a tag and the CI workflow automatically builds and uploads the MSI:
```bash
git tag v1.1.0
git push origin v1.1.0
```

---

## 🤝 Contributing

This is an internal BHP Law tool. For contributions or feature requests:

1. Contact the IT Department
2. Submit a feature request form
3. Wait for approval before making changes

---

## 📄 License

**Proprietary - BHP Law Internal Use Only**

See [LICENSE](LICENSE) file for full terms.

---

## 🆘 Support

- **Documentation:** See `README_LPA_Stamper.md` and `INSTALL.md`
- **Quick Start:** See `QUICKSTART.md`
- **IT Helpdesk:** [Insert contact details]
- **Email:** [Insert email]
- **Phone:** [Insert phone number]

---

## 📅 Version History

### v1.1.0 (April 2026)
- Added Tkinter desktop GUI
- Added MSI packaging (`build/`) for Intune / SCCM deployment
- Added GitHub Actions CI/CD workflow for automated MSI builds
- Extracted `process_lpa()` for shared CLI + GUI logic
- Added per-page progress callbacks

### v1.0.0 (April 2026)
- Initial release
- Bottom right corner stamp placement
- Support for all 4 BHP Law offices
- Auto-populated date
- Interactive wizard
- White background for readability
- Last page detection
- Overflow warnings

---

## 🔮 Future Enhancements

- [x] Batch processing for multiple LPAs
- [x] GUI application
- [x] MSI packaging for Intune
- [ ] Custom stamp text templates
- [ ] Email integration
- [ ] Audit logging
- [ ] Digital signature support
- [ ] macOS/Linux support

---

**© 2026 BHP Law. All Rights Reserved.**
