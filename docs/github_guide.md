# GitHub guide

> I (the assistant) did not create a repository, push anything or add anyone. You must run these steps yourselves.

The assignment requires you to submit the Python code and the report as a zip file **via GitHub** and **add your lecturer as a
collaborator**. The examiner named in the assignment is Amandus Benjamin Coker (amandus.bcoker@limkokwing.edu.sl). Ask him for his
GitHub username.

## 1. One-time setup (only the first time on a computer)
```bash
git config --global user.name  "Your Name"
git config --global user.email "your.email@example.com"
```

## 2. Create an empty repository on GitHub
On github.com: **New repository** -> name it `DCOMP320-Data-Structures-Project` -> choose **Private** (recommended) -> do **not**
add a README, .gitignore or licence (the project already has them) -> **Create repository**. Copy the repository URL.

## 3. Initialise, commit and push (run inside the project folder)
```bash
cd DCOMP320_Data_Structures_Project
git init
git branch -M main
git add .
git status                       # check the file list looks right
git commit -m "Complete DCOMP320 final project: Hanoi, tree traversals, Huffman, graphs"
git remote add origin https://github.com/<your-username>/DCOMP320-Data-Structures-Project.git
git push -u origin main
```
If GitHub asks you to sign in, use a Personal Access Token (Settings -> Developer settings -> Personal access tokens) as the password,
or install GitHub Desktop / the GitHub CLI (`gh auth login`).

## 4. Add the lecturer as a collaborator
On GitHub: repository -> **Settings** -> **Collaborators** (or **Collaborators and teams**) -> **Add people** -> type the lecturer's
GitHub username or email -> choose the invitation. The lecturer must accept the invitation. With the GitHub CLI:
```bash
gh api -X PUT repos/<your-username>/DCOMP320-Data-Structures-Project/collaborators/<lecturer-username>
```
Paste the repository link into the report cover page.

## 5. Group workflow (everyone contributes)
```bash
git pull                          # get the latest work first
git checkout -b feature/my-part   # optional: work on a branch
git add <files>
git commit -m "Describe what you changed"
git push
```
Make sure every member has commits - the commit history shows who contributed.

## 6. Create the zip file for submission
Download from GitHub (**Code -> Download ZIP**) or run `git archive -o DCOMP320_Project.zip HEAD`. The zip must contain the code and the report
(`docs/DCOMP320_Project_Report.docx`). Print the report for the hard copy after inserting your screenshots and group details.

## Troubleshooting
- `rejected ... fetch first`: run `git pull --rebase origin main` and push again.
- Wrong remote: `git remote set-url origin <correct-url>`.
- Forgot a file: `git add <file>`, `git commit -m "Add file"`, `git push`.


## Publishing the Studio (Netlify) from GitHub

The folder `site/` is a static website. After pushing the repository, in Netlify choose
Add new site > Import an existing project > GitHub, pick the repository and set the publish
directory to `site` (the build command stays empty; `netlify.toml` already says this).
The live site for this project is https://soft-brigadeiros-6d8bfc.netlify.app/

After you have the repository link, put it in `docs/links.json` (the `github` value), run
`python docs/build_study_guide.py` to regenerate the study guide with the GitHub QR code, and ask for the slides
to be updated with the same link (or make the QR with `python docs/make_qr.py <link> docs/qr_github.png`).
