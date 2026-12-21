# Swift Platform developer documentation

A directory of public Swift projects by ThorFuchs. Each project publishes its own documentation. The directory links to those sites and the corresponding source repositories.

Run `python3 build.py`, then `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`. Open the local site and check the filters, search (press /), theme toggle and project links. The generated HTML also works offline. Opening external documentation requires a connection.

Edit the project list in `build.py`. Use a project-relative documentation path, an empty string for a live project homepage or `#documentation` for the public README. Verify the destination in a browser before switching to a Pages URL. Search covers the directory, including task keywords.

For deployment select GitHub Actions under Settings → Pages. Restrict the github-pages environment to main. Pull requests build the artifact. A push to main or a manual run on main publishes the site. Check the home page and at least one nested project link after publishing.
