# FamilyRoots 🌳

**A free, offline-first family photo archive and genealogy app.**

Every family has a story. FamilyRoots helps people preserve photographs, record family relationships, and discover possible shared ancestors without uploading private family archives. Version **0.1.0** is an independently developed working prototype.

![FamilyRoots genealogy tree, illustrated with fictional sample profiles](tree-preview.png)

## Get started

1. Download this repository using **Code → Download ZIP** and extract it to a permanent folder.
2. Open **FamilyRoots.html** in a normal desktop browser (Chrome, Edge, or Firefox). Select English or Russian.
3. Create profiles, add photographs, manually tag people, and connect parents and partners in the tree.
4. Export a full backup regularly under Data & backups. Backups are not encrypted; keep them somewhere safe.

No installation, server, third-party account, or paid subscription is required. If a browser does not allow IndexedDB for a local file, serve the folder locally using `python -m http.server 8765 --bind 127.0.0.1` and open `http://127.0.0.1:8765/FamilyRoots.html`. Browser profiles and locations have separate storage; transfer saved data using JSON export/import.

## What works today

- Bilingual profiles (English/Russian), dates, places, and biographies.
- Searchable photo archive with captions, original files, and manual person tags (JPEG/PNG/WebP/GIF; up to 25 MB per image).
- Visual family tree with parent/child and partner links, cycle prevention, and filtering by relative.
- Full JSON backup and validated restore; basic GEDCOM 5.5.1 export for genealogy software (no photos; not lossless GEDCOM import/export).
- **Opt-in local matching**: choose records to share; the export suggests deceased ancestors by default. Import a matching file from another family to compare normalized names and birth years. A match is a clue, not proof of identity or kinship.

There is **no global directory, face recognition, automatic connection, or server synchronization yet**. User data is stored in the browser's IndexedDB. The app does not make HTTP requests. Photos and records are not included in this repository. Clear-browser-data operations can remove the archive; save backups.

## Roadmap

- [ ] GEDCOM import, event timeline, albums, source citations, and relationship refinements.
- [ ] Portable encrypted backup and storage improvements for large archives.
- [ ] Invite-only collaboration with consent, roles, export, and deletion controls.
- [ ] Explore voluntary matching across families, without publishing private archives or children's profiles by default, with abuse prevention and clear evidence standards.

## English / Русский

FamilyRoots — бесплатная программа, которая работает в браузере без интернета. Создавайте карточки родственников, отмечайте людей на фотографиях, стройте генеалогическое древо, делайте резервные копии и обменивайтесь только выбранными данными о предках. Для запуска откройте `FamilyRoots.html`. Совпадение имени и года рождения не доказывает родство; проверяйте документы. Данные не отправляются на сервер, но копии архива не шифруются. Делайте резервные копии и не размещайте их публично.

## Contributing and testing

The complete program is in `FamilyRoots.html`; it is dependency-free and buildless. The optional `test_app.py` uses Playwright, synthetic data, and an isolated browser context. Check [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). The initial browser smoke test covered persistence, adding people and photos, relationship cycles, backup/restore, basic GEDCOM, matching and responsive layout, using only invented records.

Licensed under [MIT](LICENSE). Contributions are welcome, including translations and accessibility improvements.
