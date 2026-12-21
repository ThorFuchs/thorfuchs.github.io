# Swift Platform developer documentation

[Open the directory of public Swift projects by ThorFuchs](https://thorfuchs.github.io/). Each project publishes its own documentation. The directory links to those sites and the corresponding source repositories.

Run `python3 build.py`, then `python3 -m http.server 8000 --bind 127.0.0.1 --directory site`. Open the local site and check the filters, search (press /), theme toggle and project links. The generated HTML also works offline. Opening external documentation requires a connection.

Edit the project list in `build.py`. Use a project-relative documentation path, an empty string for a live project homepage or `#documentation` for the public README. Verify the destination in a browser before switching to a Pages URL. Search covers the directory, including task keywords.

## Publishing

GitHub Pages publishes the root of `main`. Only the built page belongs at `index.html`. The Pages configuration excludes the README, template and generator. Keep the `github-pages` environment restricted to `main`.

After editing the catalog or template, run `python3 build.py`, preview the result, and copy it with `cp site/index.html index.html`. Commit the updated homepage alongside the source change. The directory workflow checks the two files are identical and provides a preview artifact. GitHub's built-in Pages workflow handles deployment. Verify the homepage and a nested documentation link after publication.
