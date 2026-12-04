# Publishing steps (owner 4 Dec: PDF on LinkedIn, proof pack with the real data on Zenodo)

Nothing goes public until step 6, and step 6 is the owner's click.

## Owner, before the upload (about 5 minutes at the PC)
1. Read the whole PDF draft (`results/publication/report_draft.pdf`) and the pack README yourself, and say what to
   change. (Lesson from the AI-maths cases: the strongest complaint was that no human had read the work.)
2. Give the name to print as author and how people should contact you (for example your LinkedIn profile URL).
   They go into `publication/report.html` (byline and page 6) and `publication/zenodo_meta.json`.
3. Write the Zenodo token into `D:\PP\cell-place-memory-a0\.env.zenodo` as one line `ZENODO_TOKEN=...`
   (token made on zenodo.org > Applications > New token, with only `deposit:write` ticked).

## Agent, after that
4. `bash publication/zenodo_upload.sh draft`: creates a PRIVATE draft and reserves its DOI. The DOI is written into
   the PDF, the pack README and the citation, then the pack is rebuilt (`bash publication/build_pack.sh`), zipped,
   and the PDF is printed again.
5. `bash publication/zenodo_upload.sh files <pack.zip> <report.pdf>`: uploads both into the private draft.

## Owner
6. Open the draft on zenodo.org, check the files and the text, press **Publish**. The DOI link starts working.
7. LinkedIn: a document post with the PDF (limit 100 MB and 300 pages; ours is a few MB), the post text from
   `publication/linkedin_post.md` with the DOI link, then add the post to your profile's Featured section.

## Later (each one is the owner's decision)
- Raw results beyond the pack (about 88 GB): Zenodo allows 50 GB per record and a one-time increase up to 200 GB on
  request; split into records of under 100 files. Fingerprinting all 88 GB is a long disk job on the PC (blocked
  for now under the no-heavy-work-on-the-PC rule).
- Model code: not included in this version.
- A preprint (arXiv q-bio.NC needs an endorsement from an established author for a first submission; bioRxiv takes
  research articles with new data).
