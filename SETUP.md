# Putting Worldsmith on GitHub

## First time

1. Install [Git](https://git-scm.com/downloads) and [Node.js 22](https://nodejs.org).
2. On GitHub, click **New repository**. Name it `worldsmith`, make it **Public**, and leave every "Add a file" option off. It has to be public, or the game cannot download its own updates.
3. Unzip this project. Open the folder in File Explorer, click the address bar, type `powershell` and press Enter.
4. Run these, with your own user name in the address:

   ```
   git init -b main
   git add .
   git commit -m "Worldsmith 1.0.0"
   git remote add origin https://github.com/YOUR-NAME/worldsmith.git
   git push -u origin main
   ```

   If Git asks who you are, run `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`, then commit again.
5. Open the **Actions** tab on GitHub. "Release" builds the installers and publishes them. When it turns green, your download page is ready at `https://github.com/YOUR-NAME/worldsmith/releases/latest`.

**Release failed with a permission error?** Go to **Settings > Actions > General > Workflow permissions**, choose **Read and write permissions**, save, and re-run it from the Actions tab.

## Every new version

1. Make your changes. Check them with `npm start` and `npm test`.
2. Raise `"version"` in `package.json`, for example `1.0.0` to `1.1.0`.
3. Add a matching section to `CHANGELOG.md`, such as `## 1.1.0`. It becomes the release notes.
4. Run:

   ```
   git add .
   git commit -m "Worldsmith 1.1.0"
   git push
   ```

Installed games check for updates at start and every four hours. They download the new version in the background and show **Restart and update**. If you push without changing the version, nothing is released.

## Good to know

- **Unsigned app.** Windows warns people the first time they install. Removing the warning needs a paid code-signing certificate.
- **Test the update once.** Install 1.0.0 from your release page, then release 1.0.1 and open the game. You should see the update button.
- **License.** `package.json` says `UNLICENSED`, which means others can see the code but have no right to reuse it. Add a LICENSE file if you want to allow that.
