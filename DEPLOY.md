# Publish The Fear of Numbers from Windows

GitHub stores your project. Vercel hosts the dashboard and provides HTTPS. Cloudflare manages DNS for a domain you own. The included site runs without a backend, API keys, npm dependencies or a cloud database. You can stop after Vercel if you do not have a domain.

## 1. Extract the ZIP

Save Fear-of-Numbers-GitHub.zip in Downloads. Open PowerShell and run each block separately, stopping on any error. Extract once into a fresh folder.

```powershell
Set-Location "$HOME\Downloads"
Expand-Archive -LiteralPath .\Fear-of-Numbers-GitHub.zip -DestinationPath .\pisa-release
Set-Location .\pisa-release
Start-Process .\public\index.html
```

If you extracted manually, open a terminal in the folder containing vercel.json. Do not run the commands in the ZIP viewer. Optional validation with Python installed: py check_site.py.

## 2. Install missing tools only

```powershell
winget install --id Git.Git -e
winget install --id GitHub.cli -e
winget install --id OpenJS.NodeJS.LTS -e
```

Reopen PowerShell so PATH is updated.

```powershell
Set-Location "$HOME\Downloads\pisa-release"
git --version
gh --version
node --version
npm.cmd --version
npx.cmd --yes vercel@latest --version
```

## 3. Upload the project to GitHub

Use your own GitHub account. If Git needs an identity, use your verified GitHub email or your GitHub-provided private noreply address.

```powershell
gh auth login --web --git-protocol https
gh auth setup-git
git init -b main
git config user.name "Dr. Supriya Nagpal"
git config user.email (Read-Host "GitHub email or GitHub noreply email")
git add .gitignore .vercelignore README.md DEPLOY.md vercel.json check_site.py public analysis docs
git diff --cached --name-only
```

Review the staged filenames. No student records, credentials or .env files should appear. The following creates a PUBLIC repository with the aggregate results, article, source code and your name. Use --private instead of --public if only the website should be public. If the repository name is taken on your account, pick a new one.

```powershell
git commit -m "Publish PISA maths anxiety analysis and responsive dashboard"
gh repo create fear-of-numbers --public --source=. --remote=origin --push
gh repo view --web
```

## 4. Deploy on Vercel

Run these commands in the repository root. Sign in to Vercel. For a new project select the desired account, choose a new project named fear-of-numbers and keep the root as ./ . Use the Other framework preset, no build command and public as the output directory. The included vercel.json sets this output directory.

```powershell
npx.cmd --yes vercel@latest login
npx.cmd --yes vercel@latest link
npx.cmd --yes vercel@latest deploy --prod
```

Copy the production URL printed by Vercel. Open it in a signed-out browser. If Vercel asks visitors to sign in, check the project's Deployment Protection settings for production. Keep preview protection if desired.

For automatic deployments, connect your GitHub account to Vercel and allow its GitHub app to access this repository. Run the following once if it is not connected.

```powershell
npx.cmd --yes vercel@latest git connect
```

Alternatively, import the same repository through Vercel's Add New Project screen instead of the CLI deployment. Do not create the project twice. Check that main is the production branch.

## 5. Use a Cloudflare domain

A dedicated subdomain such as maths.example.com avoids replacing an existing website. Use your actual domain. The parent zone should be active in Cloudflare. If it is not, add the domain there, review the imported DNS including email records, and follow Cloudflare's nameserver setup at your registrar. Do not change an existing zone without checking its services.

```powershell
$Domain = Read-Host "Full dashboard hostname, e.g. maths.example.com"
$Project = Read-Host "Exact Vercel project name"
npx.cmd --yes vercel@latest domains add $Domain $Project
npx.cmd --yes vercel@latest domains inspect $Domain
```

In Cloudflare, choose the parent domain, then DNS and Records. Use the exact record Vercel requests. For a subdomain this is normally a CNAME.

| Field | Value |
| --- | --- |
| Type | CNAME for a subdomain, or the record type Vercel specifies |
| Name | maths for maths.example.com, or @ for the root domain |
| Target | Copy the project-specific target shown by Vercel. Do not include https:// or a path. |
| Proxy status | DNS only, grey cloud |
| TTL | Auto |

If Vercel requests ownership verification, add its TXT record exactly as displayed. Keep existing mail records intact. A CNAME cannot coexist with another record at the same name. Use a different unused name if needed. For both www and the root, add and inspect each separately in Vercel and choose a canonical redirect.

## 6. Verify before sharing

```powershell
Resolve-DnsName $Domain
npx.cmd --yes vercel@latest domains inspect $Domain
curl.exe -I "https://$Domain"
Start-Process "https://$Domain"
```

Wait for DNS and TLS issuance if verification is pending. Check for a successful HTTPS page, following any intended redirect. Test the public URL in a private browser and on a phone using mobile data. Check Overview, Groups, Compare, Research, the country selector, and map zoom. Share the production URL, not the GitHub code page or the Vercel administration URL.

## 7. Update later

Edit public/index.html. If you are using a newly downloaded Dashboard.html, copy it into public as index.html instead of creating a second site file. Keep a backup of your original work.

```powershell
git status
git add public/index.html
git commit -m "Update dashboard"
git push origin main
```

A connected repository triggers a deployment. Without the integration run npx.cmd --yes vercel@latest deploy --prod again. If deployment shows a 404, check that public/index.html is committed and that the project root contains vercel.json. If the custom domain fails but the Vercel URL works, recheck the DNS target, proxy status and ownership verification.

## Official documentation

[GitHub CLI](https://cli.github.com/manual/gh_repo_create) · [Vercel deploy](https://vercel.com/docs/cli/deploy) · [Git connection](https://vercel.com/docs/cli/git) · [Domain commands](https://vercel.com/docs/cli/domains) · [Vercel proxy guidance](https://vercel.com/docs/security/reverse-proxy) · [Cloudflare DNS](https://developers.cloudflare.com/dns/proxy-status/)
