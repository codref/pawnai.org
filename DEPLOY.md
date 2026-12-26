# Putting pawnai.org online

**GitHub Pages is enough.** The site, the guide and the clickable demo are plain files. The demo
replays a recording inside the visitor's browser, so it needs no Pawn server, database or model.
A dedicated server is optional and covered at the end.

| | Size today | GitHub Pages limit |
|---|---|---|
| Published site | about 50 MB | 1 GB |
| Traffic | about 2 MB for a first visit to the demo, more if audio is played | 100 GB a month (soft) |

Nothing on your own machine is exposed. Pawn and the demo server that made the screenshots stay at home.

## Before the first push

1. **Clear old demo files.** `static/demo/assets` still holds files from earlier builds, and git would
   keep them for good. Delete the folder and build it again:

   ```bash
   rm -r ~/projects/hugo-pawnai/static/demo/assets
   ```

   ```bash
   cd ~/projects/parakeet/portal && PAWN_SITE=~/projects/hugo-pawnai npx vite build --config vite.webdemo.config.ts
   ```

2. **Run the checks.** This includes the scan for private words, which only works on this machine
   because the word list comes from your own settings. GitHub cannot run it.

   ```bash
   cd ~/projects/hugo-pawnai && make check
   ```

3. **Decide whether the repository is public.** GitHub Pages is free for public repositories; a
   private one needs a paid plan such as GitHub Pro. The website is public either way. A public
   repository also shows the page sources, the file names of Pawn's internal documents, and the name
   and email in your git commits.

4. **Check that you own pawnai.org.** The name did not resolve when this was written.

## Publish with GitHub Pages

1. On GitHub, create an empty repository, for example `codref/pawnai.org`. Add no README or licence.
2. **Verify the domain**, so nobody else can claim it: your profile picture, **Settings**, **Pages**,
   **Add a domain**, `pawnai.org`. GitHub shows a TXT record named
   `_github-pages-challenge-codref.pawnai.org`. Add it at your DNS provider, then click **Verify**.
   Keep the record.
3. In the repository: **Settings**, **Pages**. Set **Source** to **GitHub Actions**, enter
   `pawnai.org` as the custom domain and save. Do this before the DNS records in the next step.
4. At your DNS provider, remove any default records for the bare domain and `www`, then add:

   | Type | Name | Value |
   |---|---|---|
   | A | `@` | `185.199.108.153` |
   | A | `@` | `185.199.109.153` |
   | A | `@` | `185.199.110.153` |
   | A | `@` | `185.199.111.153` |
   | AAAA | `@` | `2606:50c0:8000::153` |
   | AAAA | `@` | `2606:50c0:8001::153` |
   | AAAA | `@` | `2606:50c0:8002::153` |
   | AAAA | `@` | `2606:50c0:8003::153` |
   | CNAME | `www` | `codref.github.io` |

   Do not add a wildcard record (`*`). Mail records (MX) are not affected.
5. Commit the site and push it to `main`. **This push publishes the site.**

   ```bash
   cd ~/projects/hugo-pawnai && git remote add origin git@github.com:codref/pawnai.org.git
   ```

   ```bash
   cd ~/projects/hugo-pawnai && git push -u origin main
   ```

6. Watch the **Actions** tab. When DNS has spread (up to 24 hours), turn on **Enforce HTTPS** in
   **Settings**, **Pages**.

Until the domain works, the site looks broken at `codref.github.io/pawnai.org/`, because its links
start at the top of the domain. Use the local preview (`make serve`) instead.

### Check the result

- `https://pawnai.org/`, a guide page and `https://pawnai.org/demo/` open over HTTPS.
- `https://www.pawnai.org/` goes to `https://pawnai.org/`.
- A wrong address shows the site's own "not found" page.

## The GitHub Actions

| Workflow | Runs | Does |
|---|---|---|
| **Build** (`build.yml`) | on pull requests, and inside the other two | Builds the site, checks links, missing pictures, outside requests and size |
| **Publish to GitHub Pages** (`pages.yml`) | at every push to `main`, or by hand | Build, then publish |
| **Publish to own server** (`server.yml`) | by hand only | Build, then copy to your server |

If a check fails, nothing is published and the site stays as it was. The Pages workflow needs no
passwords or keys.

## Updating the site later

1. Change pages and preview them with `make serve`.
2. After changing Pawn, `make guide-check` lists guide pages whose source document changed.
3. SALLAMA's screenshots come from a separate instance: `make sallama-setup`, `make sallama-serve` in
   one terminal, `make sallama-shots` in another. Its comparison pages carry the date they were
   checked; read the linked sources again before you change that date.
   SALLM's diagrams come from `make sallm-diagrams`. With the separate SALLAMA running,
   `python tools/sallm/try_guide.py content/sallm/guide WORK_FOLDER` runs every Python example of its
   guide; use a Python that has `sallm-agent`.
4. New screenshots or a new demo recording come from the demo server; see `demo/README.md` in the
   Pawn repository. A demo rebuild adds new files without removing old ones, so repeat step 1 of
   "Before the first push" first.
5. `make check`, commit, push.

To undo a bad update, run `git revert` on that commit and push. You can also open the last good run
in the **Actions** tab and choose **Re-run all jobs**.

The demo always shows the morning of its recording, 24 December 2026, whatever the visitor's date or
time zone. It never needs refreshing.

## Optional: your own server

Choose this if you outgrow the traffic limit, or want your own logs and headers. Any small Linux
server works; it only serves files.

1. **Folder and user**, on the server. The copy deletes everything in the folder that is not part of
   this site, so **never point it at the folder of codref.org or another site**.

   ```bash
   sudo useradd --create-home --shell /bin/sh pawnsite && sudo install -d -o pawnsite /srv/pawnai.org
   ```

   Install `rsync` too. Its helper `rrsync` limits the key to that one folder.

2. **A key for GitHub only**, on your computer:

   ```bash
   ssh-keygen -t ed25519 -N "" -C pawnai-deploy -f ~/.ssh/pawnai_deploy
   ```

   Put the public half in `/home/pawnsite/.ssh/authorized_keys` on the server, on one line:

   ```text
   command="rrsync -wo /srv/pawnai.org",restrict ssh-ed25519 AAAA... pawnai-deploy
   ```

3. **Tell GitHub**: in the repository, **Settings**, **Environments**, create `server` and add:

   | Kind | Name | Value |
   |---|---|---|
   | Variable | `DEPLOY_HOST` | the server's name or address |
   | Variable | `DEPLOY_USER` | `pawnsite` |
   | Variable | `DEPLOY_PORT` | only if it is not 22 |
   | Secret | `DEPLOY_SSH_KEY` | the content of `~/.ssh/pawnai_deploy` |
   | Secret | `DEPLOY_KNOWN_HOSTS` | the output of `ssh-keyscan -p PORT HOST`, after comparing the fingerprint with the server's own |

4. **Web server.** With Caddy, which gets the HTTPS certificate by itself:

   ```text
   pawnai.org {
       root * /srv/pawnai.org
       encode zstd gzip
       file_server
       handle_errors {
           rewrite * /404.html
           file_server
       }
   }
   www.pawnai.org {
       redir https://pawnai.org{uri} permanent
   }
   ```

5. In the **Actions** tab, run **Publish to own server**.
6. Point the A and AAAA records at the server instead of GitHub, and `www` at `pawnai.org`. Then
   remove the custom domain in **Settings**, **Pages**.

### Using both

One address can only point at one of them. A sensible mix is GitHub Pages for the public site, with
the server workflow run now and then as a standby copy. If GitHub is down, change the DNS records.
