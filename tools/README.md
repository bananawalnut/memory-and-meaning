# Maintaining the resource library

The [catalogue](../resources/catalog.jsonld) holds one record per resource. Its inline JSON-LD context uses the [Schema.org](https://schema.org/) vocabulary, including [ScholarlyArticle](https://schema.org/ScholarlyArticle), [Course](https://schema.org/Course) and [LearningResource](https://schema.org/LearningResource). It can be read without fetching a remote context.

## Add a source

1. Search for the URL, DOI and title first. To add a mirror or a page link for an existing work, append it to that work’s `sameAs` array. Keep the main `url` usable on its own.
2. For a new source, copy a similar entry in `@graph`. Choose a new `@id` by increasing the largest numeric suffix. Keep the ID when correcting a URL or title. Give a distinct edition a new ID if its text or pagination changes. Never reuse an ID.
3. Supply the Schema.org type, title in `name`, one primary HTTPS link in `url` and one of the genres listed in [library.py](library.py). Include authors in publication order, year, topic and identifiers where available. The short credits in the table expand to full author lists in the catalogue.
4. Cite the source in the lesson or research section using a Markdown link. Unassigned works are shown as further reading. Keep private notes, progress, credentials and downloaded material outside the public course.
5. Rebuild and check from the repository root using the environment described in the [project guide](../README.md).

```sh
.venv/bin/python tools/build_reader.py
.venv/bin/python tools/build_reader.py --check
.venv/bin/python -m unittest discover -s tools
```

## Import an ordered list

Read both `@graph` arrays. Index the catalogue by `@id`. For each [reading list](../resources/reading-lists.jsonld), sort its `itemListElement` by integer `position` and look up each `item.@id` in that index. The list’s `url` opens its source section. The IDs identify records and need no network lookup.

For example, the list ending in `#list-week-W56` links to the lesson on dense memories and convex hulls. The same paper may occur in several lists. Within one section its first citation sets its position. The order reflects citation order and carries no information about mandatory reading or prerequisites. A section with no external citations has no list.

Commit the catalogue and source changes along with the generated `resources/README.md`, `resources/reading-lists.jsonld` and `reader/index.html`. The rebuild checks identities, source coverage, internal reader links and generated files. It runs offline and cannot guarantee external availability.
