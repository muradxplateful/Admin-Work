---
name: ad-brief-batch
description: Turn Murad's batch doc of plain ad scripts (hooks, body, reference) into finished video ad briefs, one Google Doc per concept in the 3-tab structure (Brief, Script, Editor Brief), then, after Murad approves, create the ClickUp tasks in Creative Pipeline with the ad names and make the paste sheet for the Naming Convention Builder. Use when Murad shares a batch doc link and asks to build, format or brief the ads, or runs /ad-brief-batch.
---

# Ad brief batch

## Current process (from 2026-11-23): tickets only, no ad names

Ad names are now generated automatically when a ticket moves to "to launch". Do NOT
claim AIDs, build names or make a paste sheet. Each Creative Pipeline task
(list `901516927548`) must have, or the automation comments asking for a fix:

1. Name `PF - <PRODUCT> - W<ww> - <ConceptName>` (ISO week of the day the task is made).
2. Hooks numbered H1, H2, H3 ... one ad per hook. Batch briefs label them "Hook 1:",
   so copy each hook into the task description as `H1: <hook text>` under
   "**Hooks (one ad per hook):**", and add the no-hook version as the last H
   (`H7: No hook (the video starts at the body)`). Statics: fill Number of Ads instead
   (no such field on the list yet in November 2026; ask Murad if a static comes up).
3. The brief: link the concept's tab in the batch doc on the "Brief and Script doc:"
   line (`.../edit?tab=<tabId>`).
4. Meta ticked (and/or Applovin, field `applovin`); neither ticked means Meta.
5. Ad Type, Awareness, Format, Persona, Angle, FB Page, Owner, Video Editor filled:
   - Format: one of `clickup.format_options` (VO + B-roll = UGC Broll, songs =
     AISong, Pixar = Pixar Animation, AI presenter = AI Avatar, 2D/whiteboard =
     Animation, drama = Cinematic, studio = Professional, podcast = Podcast).
   - Persona: the Ad Glossary persona code (FWMHolidayHostess, JVSBulkBuyer ...).
   - Facebook Page: since 2026-12-28 this is the required dropdown `3960fe09-6827-45d7-83ff-3c446218975c`
     (the old "FB Page" text field is gone). Read each ad and pick the page that fits who is speaking:
     founder speaking as the brand = PlatefulKitchen (`cd182a51-b6b8-463d-8b2a-99199a72fc5e`);
     microplastics / health angle = TheKitchenSafetyExpert (`7c845b44-1222-4872-a60e-51427f083901`);
     chef speaker = ChefBenHarrison (`674bc230-dfc2-4dab-ab30-54808c77d284`); a named speaker who matches
     a personal page (e.g. "Linda" = LindaHarper `2d444111-8262-46a4-8d80-133f11225483`); everything else
     (VO + B-roll, unnamed UGC, animation, timelapse) = FamilyKitchenGuide (`d46b8706-f33e-4da5-841a-49f5f0a73f05`).
     List the page picks in the final message so Murad can correct them.
   - Angle: the brief's Angle line in title case. Owner: Murad. Headline stays "x".
   Also set Week (`week_options`), Product Line, Concept Type (New Concept), Launch
   Date and due date (both 3 days after creation), and assign only the editor.

**Before uploading (rule from 2026-12-24):** when Murad shares a batch doc, check its sharing
with Drive `get_file_permissions` (`anyoneWithLink` = public), or ask him whether the doc's link is set to public (anyone with the link can view), so the
editors can open the brief links in the tasks. Do not create any ClickUp tasks until he
confirms the link is public. Reading the doc and preparing the tasks while waiting is
fine.

**Yapper ads (rule from 2026-12-29):** a yapper brief for a named UGC creator ("assign this
yapper to Rares for <creator>") does NOT go to Creative Pipeline. Create one task in the UGC Creators
list (`901519263598`, Content Sourcing folder), assigned to Rares Daia (`100691250`), Owner Rares,
named `<Concept> <PRODUCT> Brief - <Creator>`. Copy the description layout of Rares' own brief tasks
(Creator Info, Brief with the doc as Script Link, Post Production Info, the To Dos checklist, the
Tagbox SOP link). No due date. The edit ticket in Creative Pipeline comes later, once footage is in.

Steps: read the batch doc (`read_doc`, tab IDs and text via python), pick editors by
format (standing rules below), create the tasks one call at a time (the connector
drops parallel calls), read them back with `task.get_many` and check every field
above. Final message: task links, editors, and the field choices to confirm.

The sections below are the older full process (separate docs, `names.py`, paste
sheet). Use them only if Murad asks for names or separate docs again.


Manual run, one batch at a time. Nothing goes to ClickUp or the paste sheet until
Murad approves the review summary.

Read first: `reference/brief-structure.md` (what each tab contains), `reference/naming.md`
(ad names), `scripts/config.json` (IDs). Also follow the `google-workspace` skill rules
(guard every Docs batch with the latest `revisionId`) and the Plateful Drive rules
(company files never go in My Drive). No em dashes or en dashes in anything you write.

Work in a batch folder in the scratchpad, for example `<scratchpad>/batch-2026-11-10/`.
`S` below is this skill's `scripts/` folder.

## 1. Read the batch and the intake

1. Read the batch doc with Drive `read_file_content` (`includeComments: true`). Each
   tab (or each H1 section) is one concept.
2. For each concept, take the intake header (`templates/batch-intake.md`): FORMAT,
   EDITOR, FB PAGE, FUNNEL, LAUNCH, optional CONCEPT NAME, NARRATOR, NOTES. Collect
   everything missing across the whole batch and ask **once**, in one message.
3. Note anything odd in the scripts while reading (two identical hooks, offers that
   differ between concepts, typos in the VO). Do not fix the VO; ask in the same message
   or list it in the review.

## 2. Read the naming data

```bash
python3 $S/sheet_read.py "'Ad Glossary'!D8:AN110" glossary.json
python3 $S/sheet_read.py "'AdSet Glossary'!H7:H16" funnels.json
python3 $S/sheet_read.py "'Meta Ad Name Builde'!B<last_known_free_row - 10>:C<+400>" builder.json
```

`last_known_free_row` is in `config.json`. The team fills the builder fast (about 600
rows in five days in November 2026), so if `names.py` says there is no free block,
read further down (up to row 6503, the end of the prefilled AIDs) and tell Murad if the
prefilled AIDs are running out. If `sheet_read.py` fails, use the Sheets `get_values`
tool with the same ranges and save each result to the same file name.

## 3. Write one concept file per concept

Copy `templates/concept.example.json` (a finished, tested concept: ReturnedOrderVoicemail) and fill it in `concept-<Name>.json`:

- meta: concept (CamelCase), product code, funnel, editor (a key of `editors` in
  `config.json`; add a new editor there first, with their ClickUp user ID from
  `clickup_get_workspace_members` and their Ad Glossary spelling), fb_page, launch_date,
  awareness (unaware, problem, solution, product, most), concept_type (new, iteration...),
  persona_label, no_hook_variation (true for Song ads by default).
- `naming`: glossary values for format, persona, pain, story, mech, actor, itnn,
  duration, geo, version, ad_type. Pick from `glossary.json`; never invent a value.
- `hooks` and `source_body`: copied verbatim from the batch doc (used for the
  word-for-word check).
- `tabs`: the full content of Brief, Script and Editor Brief, following
  `reference/brief-structure.md` line by line. Get beat times from `timing.py`:
  write the beats to `beats-<Name>.json` and run `python3 $S/timing.py beats-<Name>.json`.

## Standing rules from Murad

- **Editors** are Kamran Zafar, Muhammad Haris and Azlaan Tauheed. When the batch names
  no editor, assign by format (see `editor_formats` in `config.json`): dramas and
  cinematic dialogue ads to Muhammad Haris, B-roll story and song ads to Azlaan,
  faceless VO to Kamran. Spread the batch so each gets a similar share.
- **Deadline:** due date = 3 days after the tasks are made, and Launch Date is the same
  day (`clickup.due_days_after_creation`). Put `due_date` and `launch_date` in each
  concept file.
- **Funnel by awareness** (when the batch gives none): unaware or problem aware = TOF,
  solution aware = MOF, product or most aware = BOF.
- **FB page in the names:** FamilyKitchenGuide unless told otherwise. The ClickUp FB Page
  and Headline fields stay "x".
- **Ad name format values** that match past ads: dramas = FullAI, song ads = AISong,
  VO + B-roll with talent = Broll, faceless VO = Faceless.

## 4. Create the docs (drafts)

**Default since 2026-11-16: no separate docs.** When the batch doc already holds the
full briefs with one tab per concept, Murad wants the ClickUp task to link straight to
that concept's tab: `https://docs.google.com/document/d/<batch doc id>/edit?tab=<tabId>`.
Get the tab IDs from `read_doc` (the result saves to a file; walk `tabs` and
`childTabs` with python), put that link in each concept file as `doc_url`, and skip the
rest of this step. Only build separate docs when Murad asks for them.


**When the batch doc already holds full briefs** (one parent tab per concept with
"N · Brief", "N · Script" and "N · Editor Brief" child tabs), don't rebuild the text.
For each concept: `copy_file` the batch doc into the concepts folder with the concept's
title, `read_doc` the copy (it saves to a file; read tab IDs with python), then one
`update_doc` call that `deleteTab`s every other concept's parent tab and renames the
three child tabs to Brief, Script and Editor Brief (`updateDocumentTabProperties` works
now). The copy keeps Murad's formatting exactly. Tab IDs are the same in every copy.

**When the batch is plain scripts**, build each doc from the template:


For each concept:

1. Drive `copy_file` of `drive.brief_template_doc_id` into `drive.concepts_folder_id`,
   title `YYYY-MM-DD - Brief - PF - <CODE> - W<ww> - <ConceptName>` (today's date).
2. Docs `read_doc` the copy. A large result is saved to a file; use that path. A fresh
   copy of the template is small and comes back inline: then write a minimal doc file
   with `documentId`, `revisionId` and, per tab, `tabProperties` (tabId, title) and the
   body's last `endIndex` (see `templates/doc.minimal.example.json`).
3. Build the requests and send their `documentId`, `requests` and `writeControl` to
   Docs `update_doc`. Keep each call under about 25 KB (bigger tool output gets cut
   off before you can copy it): send Brief and Script together, then read again and
   send Editor Brief on its own.
   `python3 $S/doc_requests.py build --spec concept-<Name>.json --doc <read path> --tab Brief`
   (`--tab Script`, `--tab "Editor Brief"`, or `--tab ALL` when the total is small).
   Requests for different tabs built from the same read can go in one call.
   A long tab (a cinematic Editor Brief can pass 13,000 characters) still goes over
   25 KB on its own: split it with `--lines 0:<n>` (replaces the tab with lines
   0 to n) and then, after a fresh read, `--lines <n>:` (appends the rest).
4. `read_doc` again and run `python3 $S/doc_requests.py verify --spec concept-<Name>.json --doc <read path>`.
   It must print ALL OK. Fix and resend anything that fails.
5. Put the doc link (`https://docs.google.com/document/d/<id>/edit`) in the concept
   file as `doc_url`.

## 5. Plan names and checks

```bash
python3 $S/names.py plan --concepts concept-*.json --glossary glossary.json \
  --funnels funnels.json --builder builder.json --out plan.json
```

It claims the next free block of AIDs, builds every name, the ClickUp payloads and
runs the checks: glossary spelling, unique AIDs, one name per video, duplicate hooks,
hooks and body word for word in the Script tab, dashes, week, offer consistency.
Fix every ERROR (edit the concept file, rebuild the doc tab if text changed) and run
it again until CHECKS PASSED.

## 6. Review (stop here)

Send Murad one message with:
- a link to each brief doc;
- the table `names.py` printed (concept, editor, videos, AIDs, naming values);
- every WARNING, and every open question or assumption (concept names you chose,
  editor split, narrator, claims to check).

Wait. Apply any changes he asks for (doc edits through `update_doc`, concept file
edits, then `names.py plan` again). Do not publish until he approves.

## 7. Publish (after approval)

1. Re-read `builder.json` and run `names.py plan` again, in case someone took the
   AIDs since the review. If the AIDs changed, tell Murad the new range. `plan` numbers
   from the first row after the last filled one (`--gap 0`, the default), because Murad
   pastes there. Teammates fill the builder fast (in November 2026 a block was taken
   within minutes several times), so make the paste sheet first, then the ClickUp
   names, and read the builder again at the end. If rows were taken, re-plan, rewrite
   the sheet's AIDs and update the task descriptions. If Murad sends back the names he
   actually pasted, put those in the tasks.
   The ClickUp connector drops parallel calls: create and update tasks one call at a time.
2. For each concept in `plan.json`, call ClickUp `clickup_create_task` with its
   `clickup` payload (list_id, name, status, assignees, markdown_description,
   custom_fields). Save the returned task URLs to `task-urls.json`
   (`{"ConceptName": "https://app.clickup.com/t/..."}`).
   Task conventions (from Murad's own tasks): only the editor is assigned (Murad is
   Owner), FB Page and Headline are "x" until he fills them, Angle is the Brief tab's
   "Angle:" line in title case, and Format, Concept Type and Persona are left empty.
   If Murad has already made some of the tasks himself, read one with
   `clickup_get_task` first and match it.
3. Check one task with `clickup_get_task` (include custom_fields).
4. Paste sheet. Fastest way: write the `names.py paste` values to a CSV in the batch
   folder and upload it with Drive `create_file` (`contentMimeType: text/csv`,
   `base64Content: sha256:<hash>:<absolute path>`, parent the concepts folder); it
   converts to a Sheet without echoing every row. Then rename the tab to `Ad Names`
   (get its sheetId with Sheets `get_spreadsheet`), bold and freeze row 1, and read
   the last rows back. Otherwise: Drive `create_file` (spreadsheet) in the concepts folder, title
   `YYYY-MM-DD - Export - Ad Names - PF - W<ww> - <short batch name>`. Run
   `python3 $S/names.py paste --plan plan.json --task-urls task-urls.json` and write
   its `values` to `Sheet1!A1` with Sheets `update_values`; rename the tab to
   `Ad Names`, bold and freeze row 1. Read row 2 back to confirm.
5. Set `sheet.last_known_free_row` in `config.json` to `plan.json` `last_row + 1`,
   and commit that change to the repo.

## 8. Final message

Short: the task links (as markdown links with the task name), the paste sheet link and
where to paste it (`paste_at` from `names.py paste`, values only, Ctrl+Shift+V), and
anything still open. Link every doc and sheet you name.

## Known limits

- Tab renames (`updateDocumentTabProperties`) and `deleteTab` work as of November 2026;
  earlier they returned an internal error.
- `replaceAllText` gives the replacement the style of the first character it replaces;
  for small edits next to a bold label, delete and insert at the exact range instead.
- The Naming Convention Builder is view-only for the cloud account; keep the paste
  sheet.
- ClickUp custom field and option IDs live in `config.json`. If a create call fails on
  a field, read the list's fields with `clickup_get_custom_fields` (list
  `901516927548`) and update the config.
