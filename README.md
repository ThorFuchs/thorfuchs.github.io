# Swift Platform developer documentation

[Open the directory of public Swift projects by ThorFuchs](https://thorfuchs.github.io/). Each project publishes its own documentation. The directory links to those sites and the corresponding source repositories.

Run `python3 build.py`, then `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`. Open the local site and check the filters, search (press /), theme toggle and project links. The generated HTML also works offline. Opening external documentation requires a connection.

## Adding a project

Edit the project list in `build.py`. Enter the full repository name, such as `Swift-JSON` or `CirclePost`. Use an empty path for a published landing page or the relative `documentation/<module>/` path for a DocC-only site. Check that the public URL displays the expected content in a browser, including a link into the reference. A successful preview build alone does not establish that a site is live. Check the source link as well. Search matches project names, repository names and task keywords.

## App support and privacy pages

Every app has a support page and a privacy policy, in English and German, at an address that never changes, because the App Store and the app itself link to it:

| Page | English | German |
| --- | --- | --- |
| All apps | `/apps/` | `/apps/de/` |
| Support | `/apps/<path>/support/` | `/apps/<path>/de/support/` |
| Privacy | `/apps/<path>/privacy/` | `/apps/<path>/de/privacy/` |

`app-pages/apps.json` lists the apps with the operator and the contact address. `app-pages/shared/` holds the text that is the same for every app: contact, crash reports, support mail, this website and your rights. To add an app, add an entry with its path, name, devices and policy date, and a folder with `privacy.en.html`, `privacy.de.html`, `support.en.html` and `support.de.html`. The first line of a privacy file is the summary at the top of the page. The policy must match what the app does; change its date when it changes.

Run `python3 build_apps.py`, preview `site/apps`, then publish with `rm -rf apps && cp -R site/apps apps` and commit the result with the source. The build stops on unknown placeholders, broken links and languages with different sections. Don't create a repository named `apps`: its Pages site would take over the address.

## Project marks

The generator embeds the SVG files from `marks/` into the page. Use the same mark for related packages and a simple symbol for projects without a distinct site identity. Verify both themes at desktop and mobile sizes.

- [MathEngine](https://github.com/ThorFuchs/Swift-Math-Engine/blob/283ca8f1a037f2035a9eace2312ea6a1cca42a65/Examples/SwiftMathGallery/Sources/SwiftMathGallery/Resources/Brand.xcassets/EngineMark.imageset/EngineMark.svg) shares the white π on violet with the Gallery and the documentation site.
- [Content Collections](https://github.com/ThorFuchs/Swift-Content-Collections/blob/7f366b07b5edfe420f05cabb16242906b240509a/Documentation/Site/favicon.svg) uses the green catalog mark from the project site.
- [Diagram Engine](https://thorfuchs.github.io/Swift-Diagram-Engine/assets/favicon.svg) uses the published diagram mark.
- [Liquid](https://github.com/ThorFuchs/Swift-Liquid/blob/13b1b6208cb1033fc4b2522309a25dc1c077b5d4/Documentation/Site/favicon.svg) uses the drop from the site sources. Liquid Hummingbird and Liquid Vapor share it.
- [JSON](https://github.com/ThorFuchs/Swift-JSON/blob/a872f764daa4e91f31b947b416213c6afc044cb1/Documentation/Site/favicon.svg), JSON Macros, JSON Hummingbird and JSON Vapor share the same braces.
- [Typst](https://github.com/ThorFuchs/Swift-Typst/blob/main/Documentation/Site/favicon.svg), [Pivot](https://github.com/ThorFuchs/Swift-Pivot/blob/main/Docs/Site/mark.svg) and [XLSX](https://github.com/ThorFuchs/Swift-XLSX/blob/main/Documentation/Site/favicon.svg) use the mark from their project sites.
- [SQLite](https://thorfuchs.github.io/Swift-SQLite/favicon.svg), [SQL](https://thorfuchs.github.io/Swift-SQL/favicon.svg), [KV](https://thorfuchs.github.io/Swift-KV/favicon.svg), [Highlight](https://thorfuchs.github.io/Swift-Highlight/favicon.svg), [MCPFS](https://thorfuchs.github.io/Swift-MCPFS/favicon.svg) and [MCP Extensions](https://thorfuchs.github.io/Swift-MCP-Extensions/favicon.svg) use the mark from their project sites.
- [Markdown Engine](https://thorfuchs.github.io/Swift-Markdown-Engine/assets/favicon.svg) uses the mark from its project site.
- [CirclePost](https://github.com/ThorFuchs/CirclePost/blob/7903aab1df3140b7ca28c55dba6024c4bae197e7/frame/icon.svg) uses the sealed circle that all CirclePost sites share. One entry opens the start page, which links to the protocol, SDK, server and Cloudflare example.
- [CLI tools](https://github.com/ThorFuchs/homebrew-tap/blob/main/Site/assets/favicon.svg) uses the prompt mark from the site of the Homebrew tap. When a tool is added there, add its command name to the search terms and check that the description still fits.

## Publishing

GitHub Pages publishes the root of `main`. Only built pages belong at `index.html` and in `apps/`. The Pages configuration excludes the README, template, source marks and generator. Keep the `github-pages` environment restricted to `main`.

After editing the catalog or template, run `python3 build.py`, preview the result, and copy it with `cp site/index.html index.html`. Commit the updated homepage alongside the source change. The directory workflow checks the two files are identical and provides a preview artifact. GitHub's built-in Pages workflow handles deployment. Verify the homepage and a nested documentation link after publication.
