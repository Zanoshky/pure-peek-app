#!/usr/bin/env python3
"""Builds the guide pages and docs/style.css (css/tokens.css, then css/guide.css) from the bodies below.
Run after any edit and commit docs/. Fails on any dash."""
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/pure-peek-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.purepeek&amp;referrer=utm_source%3Dpurepeek-guide%26utm_medium%3Dgithub%26utm_campaign%3Dpure-peek-2026-11"
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("report.html", "Report a bug")]


def page(name, title, desc, body):
    feet = [("index.html", "User guide", "index.html"), ("report.html", "Report a bug", "report.html"), ("changelog.html", "What's new", "changelog.html"),
            ("whitepaper.html", "Whitepaper", "whitepaper.html"), ("mac.html", "Pure Peek for Mac", "mac.html"),
            ("privacy.html", "Privacy", "privacy.html"), ("terms.html", "Terms", "terms.html")]
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if p == name else ""}>{t}</a>' for h, p, t in [(h, p, t) for h, t, p in feet])
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    for bad in ("—", "–", " - "):
        if bad in body:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Pure Peek user guide</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{title} · Pure Peek user guide">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/JetBrainsMono-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="" width="34" height="34"><span>Pure Peek</span></a>
    <nav aria-label="Guide pages">{nav}</nav>
    <a class="key" href="{PLAY}">Get the app</a>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>Pure Peek by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer">{foot}</nav>
    <span class="lic">Marko Zanoski shares the guide text and images under CC BY 4.0. The Pure Peek app is proprietary.</span>
  </div>
</footer>
</body>
</html>
"""
    (D / name).write_text(html)
    # Comments and runs of white space out, so the one render blocking file is as small as it can be.
    css = (Path(__file__).parent / "css/tokens.css").read_text() + "\n" + (Path(__file__).parent / "css/guide.css").read_text()
    css = re.sub(r" ?([{};]) ?", r"\1", re.sub(r"\s+", " ", re.sub(r"/\*.*?\*/", "", css, flags=re.S))).strip()
    (D / "style.css").write_text(css + "\n")
    print(name)


page("index.html", "Home", "The user guide for Pure Peek, the offline file viewer for Android.", f"""
    <p class="kicker">User guide</p>
    <h1>Pure Peek</h1>
    <p class="lede">Open any file and see it properly: photos at full quality, PDF, CSV and Excel tables, code, logs, Markdown, Word, web pages, books, comics, zip, 7z, RAR and more. Free, no ads, no internet permission. You never need Pro to open, view or read a file of any type. The tools are Pro.</p>
    <p><strong>New in 1.39:</strong> Markdown tables now show as real tables, with grid lines, a header row and cells that wrap. A system restart no longer counts as an app crash, so your setup stays as it is. Settings choices open in a tidy drawer, so pages are shorter. Results show right on the page, with no pop up messages. More apps lists all our apps. A purchase unlocks the page you are on at once, and About shows when your plan began.</p>
    <p><strong>Since 1.35:</strong> A chosen option has a blue border, not a tick. Menus mark the chosen row with a border, not a tick. Restore purchase now says what Google Play answered.</p>
    <p><strong>Since 1.32:</strong> If Google Play has no product in your country, Pro and Insider say why. If Google Play does not work in your country, Pure Peek says that purchases are not possible. We fixed a rare crash at start on some Android 16 phones. The Language page makes a name smaller to fit. It does not break the name inside a word.</p>
    <p><strong>New in 1.28:</strong> Every screen has even spacing. Cards, labels and keys sit the same distance apart everywhere.</p>
    <p><strong>Since 1.27:</strong> Screens open faster. We fixed the reading of some XML and HTML files.</p>
    <p><strong>Since 1.26:</strong> Copy text from pictures works again. It also reads long screenshots and big photos.</p>
    <p><strong>Since 1.25:</strong> Text sizes are simpler and easier to read.</p>
    <p><strong>New in 1.24:</strong> Copy text from pictures: long press a line in a photo. Markdown looks like GitHub, with coloured code, alerts, tables, task boxes and footnotes. Pure Peek draws Mermaid diagrams in Markdown files.</p>
    <p><strong>Since 1.23:</strong> Settings is tidier. About and widgets have their own pages. Privacy, Help and About are at the end.</p>
    <p><strong>Since 1.22:</strong> Settings, Language: pick the language of the app, or follow the phone.</p>
    <p><strong>Since 1.20:</strong> Pure Peek opens OpenDocument files (text, spreadsheets and presentations), PowerPoint files and Rich Text (RTF) files. It shows a card for each slide. Password and signing screens stay out of screenshots. Big files use less memory.</p>
    <p>A Pro payment that is pending unlocks Pro when it clears. Back and the page title share one row. Text size and speed no longer open popups.</p>
    <p><strong>Since 1.12:</strong> Pure Peek has 12 more languages. Text in Greek, Cyrillic and Vietnamese uses the fonts of the app. Updates arrive inside the app. Settings and Recent keep your place. Big files are lighter.</p>
    <p>Insider is an optional monthly way to support the app. Since 1.5.16: EPUB and FB2 books, CBZ, CBR and CB7 comics, Word files with their formatting, and 7z, RAR and locked zips are free to open. The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> has fixes.</p>
    <div class="shots">
      <figure><img src="img/photo.webp" srcset="img/photo-270.webp 270w, img/photo.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="A photo of Lake Bled open in Pure Peek." width="540" height="1200" fetchpriority="high"><figcaption>A photo</figcaption></figure>
      <figure><img src="img/table.webp" srcset="img/table-270.webp 270w, img/table.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="A CSV of expenses as a table with the header row and row numbers pinned." width="540" height="1200" loading="lazy"><figcaption>A CSV as a table</figcaption></figure>
      <figure><img src="img/pdf.webp" srcset="img/pdf-270.webp 270w, img/pdf.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="A trip plan PDF with a photo and a route table." width="540" height="1200" loading="lazy"><figcaption>A PDF</figcaption></figure>
      <figure><img src="img/details.webp" srcset="img/details-270.webp 270w, img/details.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="The details sheet of a photo: pixels, colour, camera and exposure." width="540" height="1200" loading="lazy"><figcaption>About this file</figcaption></figure>
    </div>
    <div class="cta">
      <a class="btn main" href="guide.html">Read the guide</a>
      <a class="btn tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
""")

page("guide.html", "Guide", "How to use Pure Peek: opening files, photos, PDF, tables, text and code, web pages, zip and tar, audio, video, fonts and settings.", """
    <p class="kicker">Guide</p>
    <h1>How Pure Peek works</h1>

    <h2>Open a file</h2>
    <p>Pure Peek has no file browser of its own. It needs no storage permission. Files reach it in the ways that Android offers:</p>
    <dl>
      <dt>Open with</dt><dd>Tap a file in Files, Gmail, Drive or Downloads. When Android asks which app to use, pick Pure Peek, then Always. Then that kind of file opens at once the next time.</dd>
      <dt>Share</dt><dd>Share one file or more files to Pure Peek from another app.</dd>
      <dt>Open files</dt><dd>On home, this opens the file picker of Android. Pick one file or many files.</dd>
      <dt>Open a folder</dt><dd>Pick a folder once. Pure Peek shows its files as a grid or a list, newest first or by name. Open one file. Then use Previous file and Next file to go through the rest.</dd>
      <dt>Photos</dt><dd>Opens the photo picker of Android.</dd>
      <dt>Recent files</dt><dd>Home lists the files that you opened lately. Recent in the bottom bar lists all of them and keeps your place when you come back. To turn this off, go to Settings, Opening files.</dd>
    </dl>
    <p>Sometimes another app always opens a kind of file. Then Settings, Opening files names that app and takes you to its info page. On that page, Open by default, Clear defaults gives the choice back to you.</p>

    <h2>The viewer bar</h2>
    <p>Every file opens with its name, kind and size at the top. These buttons are there: Back, Find in this file (if the file has text), About this file, and More. More has Share, Open with another app and the actions for that kind of file.</p>
    <p>About this file shows the size in bytes, the kind and all that the file says about itself. It can also show a SHA-256 checksum. Ask for it.</p>

    <h2>Photos</h2>
    <p>Photos open at full resolution. Pure Peek draws them in tiles, so a big photo stays sharp when you zoom in. Pinch to zoom. Double tap for actual pixels.</p>
    <p>Double tap again to fit. The formats include JPEG, PNG, WebP, HEIC, AVIF, GIF, DNG, BMP and more. Ultra HDR photos and wide colour photos show in full on screens that can show them.</p>
    <p>About this file lists pixels, megapixels, colour space, camera, lens, exposure, ISO and the time of the shot. More has Turn a quarter and Use as wallpaper or contact photo. With Pro, Share a privacy copy sends a copy without the place and camera details. The original stays as it was.</p>
    <p><strong>Copy text from pictures (new in 1.24).</strong> Long press a line of text in a photo to select it. Boxes light up over the picture. Then pick Copy, Select all or Done. You can also choose Copy text in picture in More.</p>
    <p>It is free for everyone. It works on the phone with no internet. The Pro tool that reads the text in photos and scans does not change.</p>

    <h2>PDF</h2>
    <p>Pages render again at every zoom, so small print stays crisp. More has Go to page, First page, Last page, Copy the text of this page and Print. On dark looks, it also has Night pages, which shows PDFs as light text on dark. A PDF opens on the page where you left it. A locked PDF asks for its password. On a tablet or a wide screen, a page strip is beside the document.</p>

    <h2>Sign a PDF or a photo (Pro)</h2>
    <p>Pro includes signing. Tap the pen in the bar, or go to More, Sign this PDF or Sign this photo. Choose a signature, or draw a new one with your finger in black or blue ink.</p>
    <p>On the next screen, drag the signature into place. To change its size, drag its corner, pinch, or use Smaller and Bigger. With TalkBack, the signature has the actions Move left, right, up and down. Turn pages with the arrows to sign another page.</p>
    <p>Sign makes a new signed copy. Save it to your files, share it, or open it. The file that you opened never changes.</p>
    <p>A PDF keeps everything that it had. Pure Peek adds the signature on top as a new part of the file. A digital signature that is already in the file keeps covering what it covered. Pure Peek signs a photo at full size. It saves the photo again as a JPEG, or as a PNG if the photo has see through parts. It leaves out the location and camera details.</p>
    <p>Your signatures stay on this phone, inside Pure Peek. They are not in backups and they do not move to a new phone. To see and delete them, go to Settings, Signatures.</p>

    <h2 id="clean">Share a privacy copy (Pro)</h2>
    <p>Files say more than they show. A photo can hold the place of the shot and the phone that took it. A Word or Excel file names its author, who saved it last and the company. Comments carry names. Songs and videos carry tags, places and dates. A camera file name like PXL_20261030_123456.jpg tells the second of the shot.</p>
    <p>More, Share a privacy copy makes a copy with all of that taken out. Then it gives the copy to the app that you pick. What the file shows stays the same: no new compression, the same pages, the same sound.</p>
    <ul>
      <li>Photos: JPEG, PNG, WebP, HEIC and AVIF lose GPS, camera, lens, dates, owner and serial fields, XMP, IPTC, comments and content credentials. A JPEG keeps its colour profile and which way up it goes. An Ultra HDR photo keeps its HDR. The tool cuts off the video of a Motion Photo.</li>
      <li>PDF: Pure Peek writes the copy new. It has no author, creator, producer, dates, XMP or file ID. Comments have no names. Photos in the PDF lose their camera details. A digital signature cannot stay valid in a changed file, so the copy leaves it out and says so.</li>
      <li>Word, Excel and PowerPoint (and the LibreOffice formats): author, last saved by, company, manager and dates go. Authors of comments and changes lose their names. The tenant label that Office files can carry goes also. Pure Peek cleans pictures inside like photos.</li>
      <li>Books: an EPUB loses the author, with the sort form of the name of the author. The tool also tells you about notes that book programs such as calibre leave in the file.</li>
      <li>Songs and videos: MP3 and FLAC lose their tags and cover art. A FLAC also loses an old ID3v1 or APE tag at its end. MP4, MOV, M4A and 3GP lose their place, tags and dates.</li>
      <li>Zip: Pure Peek cleans every photo, PDF, Office file, song and video inside the same way. It also cleans a zip inside it. Their names lose their dates. Every file in the copy gets the same date, and the zip loses its comment. Other files go across unchanged. If Pure Peek cannot clean a file, it leaves the file out and names it.</li>
      <li>The name: dates and times come out of it. A camera name becomes photo, video or audio.</li>
    </ul>
    <p>Pro is optional. You never need it to open or view a file of any type. It is one optional purchase through Google Play. It unlocks every Pro extra that comes later.</p>
    <p>To get it, use the Pro sheet. The sheet opens when you choose Share a privacy copy or any other Pro tool. You can also go to Settings, Pro, See what Pro adds. That page also has Restore purchase for a new phone.</p>
    <p>Pro is sold only in the copy from Google Play. A copy from anywhere else opens every file just the same. Pure Peek still has no internet permission. The phone makes the copy.</p>

    <h2>Tables</h2>
    <p>CSV, TSV and Excel files open as tables. The header row and the row numbers stay pinned while you scroll. Tap a column name for Copy the column. With Pro, you also get Sort smallest to largest, Sort largest to smallest and Column stats (sum, average, smallest, largest, most common values).</p>
    <p>An Excel file with several sheets shows a tab for each sheet. More has Copy as CSV for the whole table. It also has a switch for files where the first row is data, not names. Settings sets the default.</p>

    <h2>Text, code and documents</h2>
    <p>Text, logs and code open with line numbers and wrap. You can turn off both in Settings. JSON has the tabs As saved and Tidy. Markdown has the tabs Formatted and Source (new in 1.24: Markdown looks like GitHub, see below).</p>
    <p>Word documents open with their formatting: headings, lists, tables, pictures and footnotes, flowing like a book. Bigger text and Smaller text are in More. Big files open fast. Pure Peek draws only the lines on screen, and a search of a 52 MB log takes a moment.</p>
    <p><strong>Markdown looks like GitHub (new in 1.24).</strong> Code has colour and a language label. Alerts (NOTE, TIP, IMPORTANT, WARNING and CAUTION) stand out. Tables are drawn as real tables (new in 1.39), with grid lines, a header row and cells that wrap. Task boxes, footnotes, front matter, details blocks and kbd keys all show.</p>
    <p>Mermaid diagrams in a Markdown file (flowcharts, sequence diagrams, pie charts and more) are drawn as pictures on the phone. Nothing loads from outside. Mermaid is MIT licensed.</p>
    <p>PowerPoint, OpenDocument and Rich Text (RTF) files open as readable pages. A presentation shows a card for each slide. It has Previous slide and Next slide, the slide number, and a key to copy the text of a slide. A file with the wrong name, like a picture saved as .bin, opens as what it really is, with a note. Pure Peek opens anything that it cannot show as bytes.</p>

    <h2>Find</h2>
    <p>Find in this file works in text, code, tables and PDFs. Pure Peek marks the matches. The current match stands out. Previous match and Next match go through them. The count stops at 20,000 and shows 20,000+.</p>

    <h2>Web pages and SVG</h2>
    <p>HTML files and SVG drawings show inside the app with scripts off. Pure Peek loads nothing from outside the file, so a page cannot call home. Copy the source is in More.</p>

    <h2>Archives, audio, video and fonts</h2>
    <dl>
      <dt>Zip, tar, 7z and RAR</dt><dd>Walk the folders inside a zip, tar, tar.gz, tgz, 7z or RAR, or a zip locked with a password. Tap any file to open it, and Pure Peek does not unpack the rest. You can open any file inside for free, also a locked one. A single .gz file, like a packed log, opens as the file inside. A tar has no table of contents, so a big tar.gz takes a moment to list. Pure Peek copies a big archive from shared storage inside Pure Peek before it opens, and this takes a moment.</dd>
      <dt>Audio and video</dt><dd>Play and pause, a seek bar, Back 10 seconds and On 10 seconds, speed, and Repeat. Audio shows its cover art and tags.</dd>
      <dt>Fonts</dt><dd>A sample at every size and a box to try your own words.</dd>
    </dl>

    <h2 id="books">Books and comics</h2>
    <p>EPUB and FB2 books open as a flowing page, one chapter at a time. To turn the page, swipe or tap either side, or scroll. Contents lists the chapters. Previous chapter and Next chapter go through them.</p>
    <p>Pure Peek keeps your text size, night pages and your place in each book. Links inside the book work. A link to the web asks first. Books with DRM, MOBI and AZW3 do not open.</p>
    <p>CBZ, CBR and CB7 comics show their pictures as pages, in name order. Swipe them like photos. After the last page, the swipe goes on to the next file in the folder. You can read books and comics for free. Read aloud is Pro.</p>

    <h2 id="pro">What Pro adds</h2>
    <p>You never need Pro to open or view a file of any type. The tools are Pro: signing, sorting a table, column stats and everything below. The phone makes everything, and the files that you pick never change.</p>
    <ul>
      <li>Edit, merge and split PDFs: turn, reorder and take out pages, or save pages as pictures</li>
      <li>Black out parts of a PDF or photo, with what is under the boxes truly gone</li>
      <li>Sign PDFs and photos</li>
      <li>Photos to one PDF</li>
      <li>Compare two files line by line</li>
      <li>Privacy copies with the place, camera, author, dates and other details about you taken out, one file or many at once</li>
      <li>Sort a table and see column totals and averages</li>
      <li>Make a PDF smaller to a size you pick, and shrink photos for email</li>
      <li>Lock a copy of a PDF with a password, or make a copy without one</li>
      <li>Find and black out words, phone numbers, IBANs and email addresses</li>
      <li>Convert and resize photos: HEIC, AVIF, WebP, PNG and JPG to JPG, PNG or WebP</li>
      <li>Choose what a privacy copy of a photo or video keeps, like the date without the place</li>
      <li>Watermarks on PDFs and photos, and page numbers on PDFs</li>
      <li>Read text, Markdown, Word and PDF text aloud, also with the screen off</li>
      <li>Read the text in photos and scans, on the phone with no internet</li>
    </ul>
    <p>You pay one time and you keep Pro for good. There is no account. A control that needs Pro has (Pro) after its name and opens the Pro sheet.</p>

    <h2>Settings</h2>
    <p>Settings is the last item of the bottom bar, after Home and Recent. Each row opens a small page. Back returns to Settings, at the place where you left it. Widget and About open pages of their own.</p>
    <p>Privacy, Help and About are at the end. Language lists every language that Pure Peek has. Tap one to use it in the app. Tap Follow the phone to use the language of the phone again.</p>
    <dl>
      <dt>Look</dt><dd>Follow the phone, Default Light, Default Dark or Black. Follow the phone uses Default Light by day and Default Dark at night.</dd>
      <dt>Text and tables</dt><dd>Text size, wrap long lines, line numbers, and whether the first row of a table holds the column names.</dd>
      <dt>Books, sound and Read aloud</dt><dd>Book text size, Turn pages in books and Night pages. Play again from the start for video and audio. The speed and voice of Read aloud (Pro).</dd>
      <dt>Opening files</dt><dd>Which app opens PDFs now, and how to make Pure Peek that app. Folders as a grid or a list, and newest first or by name. Remember recent files: if you turn it off, Pure Peek forgets the list at once.</dd>
      <dt>Signatures</dt><dd>Draw a new signature. See or delete the signatures that you keep. To sign with them, you need Pro.</dd>
      <dt>Widget</dt><dd>Opens a page with the widgets and how to add them: Open files, Open a folder and Photos in one tap on the home screen.</dd>
      <dt>Privacy</dt><dd>The promises, every permission that Pure Peek has and why, what happens to your files, and the privacy policy. The permissions are Google Play billing for Pro. The foreground service and media playback let Read aloud (Pro) keep reading with the screen off.</dd>
      <dt>Pro</dt><dd>See what Pro adds, buy it once, or Restore purchase.</dd>
      <dt>Help and feedback</dt><dd>How to open files, this guide, the report page, the privacy policy and the credits.</dd>
      <dt>Support the developer</dt><dd>If Pure Peek helps you, you can support it. Insider is an optional subscription, 0.99 a month through Google Play. It pays for bug fixes and new file formats. Insiders get new features first, and we read their requests first. They also get an Insider mark in About. After you subscribe, the row says thank you and opens Google Play, where you can cancel at any time.</dd>
      <dt>More apps</dt><dd>The other apps from Zanoshky.</dd>
      <dt>About</dt><dd>The last row. It opens a page with the version of Pure Peek that you have. An Insider also sees the Insider mark with its month.</dd>
    </dl>

    <h2 id="updates">Updates</h2>
    <p>When Google Play has a new version, Pure Peek can fetch it while you keep reading. Then a bar above the bottom bar says that a new version is ready. Tap Restart to use it. This takes a moment.</p>

    <h2>Languages</h2>
    <p>Pure Peek speaks English, German, Spanish, French, Portuguese, Russian, Turkish, Hindi, Indonesian, Japanese and Korean. Since 1.12 it also speaks Italian, Dutch, Polish, Czech, Swedish, Romanian, Hungarian, Greek, Ukrainian, Vietnamese, Thai and Chinese. It follows the language of the phone until you pick one. Settings, Language shows every language. Follow the phone puts it back. Greek, Cyrillic and Vietnamese text shows in the fonts of the app.</p>

    <h2>Accessibility</h2>
    <p>Every control has a TalkBack label. Touch targets are at least 48 dp. Text grows with the text size of the phone, up to 200%. Text keeps a 7 to 1 contrast in every look.</p>
""")

page("cookbook.html", "Cookbook", "Short Pure Peek recipes: open PDFs by default, read a book or a comic, look inside a RAR, privacy copies, signing, black out and more.", """
    <p class="kicker">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe takes a few taps. Recipes marked Pro need Pro. The other recipes are free.</p>

    <h2>Open every PDF in Pure Peek</h2>
    <ol><li>Tap a PDF in Files, Gmail or Downloads.</li><li>When Android asks, pick Pure Peek, then Always.</li><li>If another app took it, go to Settings, Opening files. It names the app. Open its info page and tap Clear defaults.</li></ol>

    <h2>Read a book</h2>
    <ol><li>Open an EPUB or FB2 file with Pure Peek.</li><li>Swipe or tap the sides to turn pages. Contents jumps to a chapter.</li><li>Close the book at any time. It opens again on the same page.</li></ol>

    <h2>Read a comic</h2>
    <ol><li>Open Pure Peek, Open a folder, and pick the folder with your CBZ or CBR files.</li><li>Open the first file and swipe. After the last page, the next comic starts.</li></ol>

    <h2>Look inside a RAR or a 7z</h2>
    <ol><li>Open the archive with Pure Peek.</li><li>Walk its folders and tap a file to see it.</li><li>If the archive has a lock, tap Type the password. Even a locked 7z opens for free.</li></ol>

    <h2>Send a photo without the place (Pro)</h2>
    <ol><li>Open the photo, then More, Share a privacy copy.</li><li>Pick the app to send it with. Your photo stays as it was.</li></ol>

    <h2>Sign a PDF (Pro)</h2>
    <ol><li>Open the PDF and tap the pen, or More, Sign this PDF.</li><li>Pick or draw a signature, drag it into place, then tap Sign.</li><li>Save, share or open the signed copy.</li></ol>

    <h2>Black out a phone number (Pro)</h2>
    <ol><li>Open the PDF or photo, then More, Find and black out.</li><li>Pick phone numbers, or type the words to find.</li><li>Check the boxes and save the copy. What was under them is gone.</li></ol>

    <h2>Get the text out of a scan (Pro)</h2>
    <ol><li>Open the photo or scanned PDF.</li><li>Go to More, Read the text in this photo, or Read the text in this page (for scans).</li><li>Copy the text. The phone reads it with no internet.</li></ol>

    <h2>Copy text from a photo</h2>
    <ol><li>Open the photo and long press a line of text in it.</li><li>Boxes show over the picture. Tap Select all to pick every line.</li><li>Tap Copy, then Done. Or use More, Copy text in picture.</li></ol>
    <p>This is free. It works on the phone with no internet.</p>

    <h2>See a Mermaid diagram in Markdown</h2>
    <ol><li>Open a Markdown file with a mermaid code block.</li><li>On the Formatted tab, Pure Peek draws the diagram as a picture. Source shows the text.</li></ol>

    <h2>Listen to a document (Pro)</h2>
    <ol><li>Open a text, Markdown, Word file, book or PDF.</li><li>Tap More, Read aloud. It keeps reading with the screen off.</li></ol>

    <h2>Support Pure Peek monthly</h2>
    <ol><li>Go to Settings, Support the developer.</li><li>Tap Insider. Google Play shows the price and how to cancel.</li></ol>
    <p>This is optional. Insiders get new features first. We read their requests first. To manage or cancel it, tap the row again.</p>
""")

page("runbook.html", "Runbook", "When something in Pure Peek goes wrong: the Open with list, files opening as bytes, big archives, books that will not open, Pro and the subscription.", """
    <p class="kicker">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>This page tells you what you see, why it happens, and what fixes it. More answers are in the <a href="faq.html">questions</a>.</p>

    <h2>Pure Peek is not in Open with</h2>
    <p>Another app always opens that kind of file, so Android does not ask.</p>
    <ol><li>Settings, Opening files in Pure Peek names the app.</li><li>Open its info page, Open by default, Clear defaults.</li><li>Tap the file again and pick Pure Peek, Always.</li></ol>

    <h2>A file opens as bytes</h2>
    <p>Pure Peek does not know the format, or the file has damage. It still shows the size and the checksum.</p>
    <ol><li>Check the end of the file name. A file with the wrong ending opens as what it really is, with a note.</li><li>Report it with the kind of file. Add a sample if it holds nothing private.</li></ol>

    <h2>A book will not open</h2>
    <p>Pure Peek cannot read books with DRM, or MOBI and AZW3 files. It also cannot read an EPUB that has no list of contents.</p>
    <ol><li>Get a DRM free EPUB from the shop, or convert the book on a computer.</li></ol>

    <h2>A big archive is slow to open</h2>
    <p>Pure Peek must read a 7z, a RAR or a locked zip from a real file. It first copies an archive from shared storage inside Pure Peek.</p>
    <ol><li>Wait for the copy. It happens one time each time you open the archive.</li></ol>

    <h2>A RAR or comic says it has a lock</h2>
    <p>Some RAR files hide even their file names behind a password. A locked comic does not ask for a password.</p>
    <ol><li>Unpack the file on a computer, or ask the sender for a version without a password.</li></ol>

    <h2>A photo shows no place</h2>
    <p>Android hides the place from apps that do not have the media location permission. Pure Peek does not ask for it. About this file says when this happened.</p>

    <h2>Read aloud stops</h2>
    <p>Read aloud uses the voice engine of the phone. A PDF needs Android 15 or newer for its page text.</p>
    <ol><li>Go to Android settings, Text to speech. Make sure that you have a voice. Tap Play there.</li></ol>

    <h2>Pro is missing on a new phone</h2>
    <ol><li>Sign in to Google Play with the account that bought Pro.</li><li>Go to Settings, Pro, See what Pro adds, then tap Restore purchase.</li><li>Since 1.35 it says what Google Play answered. You can see if Google Play found no Pro on this account or if Pure Peek cannot reach Google Play.</li></ol>

    <h2>Pro says it needs the Google Play version</h2>
    <p>Pro is sold only in the copy of Pure Peek from Google Play. A copy from anywhere else opens every file, but it cannot sell Pro.</p>
    <ol><li>Install Pure Peek from Google Play, then buy Pro or tap Restore purchase there.</li></ol>

    <h2>A bar says a new version is ready</h2>
    <p>Google Play fetched an update while you used the app.</p>
    <ol><li>Tap Restart. Pure Peek closes and opens again on the new version.</li></ol>

    <h2>The subscription will not start</h2>
    <p>Insider runs through Google Play. It cannot start if the phone has no account, if the Play Store is old, or if the copy is not from Google Play.</p>
    <ol><li>Open the Play Store once. Sign in if it asks.</li><li>Update Pure Peek and the Play Store, then try the row again.</li></ol>
    <p>To cancel, tap the same row. Or go to Play Store, your profile, Payments and subscriptions.</p>
""")

page("faq.html", "Questions", "Answers to common questions about Pure Peek, and what to try when something does not work.", f"""
    <p class="kicker">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>Pure Peek is not in the Open with list</h2>
    <p>Another app can always open that kind of file. Open Android settings, Apps, that app, Open by default, and tap Clear defaults. The next time you tap a file, Android asks again. Settings, Opening files in Pure Peek names the app that opens PDFs now.</p>

    <h2>Can I copy text from a photo?</h2>
    <p>Yes, and it is free. Long press a line of text in the photo, or choose Copy text in picture in More. It works on the phone with no internet. The Pro tool reads all the text in a photo or a scan at once.</p>

    <h2>Does a Mermaid diagram load anything from the internet?</h2>
    <p>No. The phone draws Mermaid diagrams in Markdown files, and nothing loads from outside. Mermaid is MIT licensed.</p>

    <h2>Can it edit files?</h2>
    <p>No. Pure Peek only shows files. It never changes or saves them again. The Pro tools, like signing, make a new copy and leave the original alone.</p>

    <h2>What is free and what is Pro?</h2>
    <p>You can open and view every file type for free. This never needs Pro. The tools are Pro: signing PDFs and photos, sorting a table and its column stats, black out, privacy copies and the rest under <a href="guide.html#pro">What Pro adds</a>.</p>

    <h2>What is Insider?</h2>
    <p>Insider is an optional subscription, 0.99 USD or EUR a month, for those who want to help more. It pays for bug fixes and new file formats. Insiders get new features before everyone else. Each feature opens to every user on a set date. We read their bug reports and ideas first.</p>
    <p>They also get an Insider mark in About with their date. Nothing free or in Pro ever moves behind it. Find it in Settings, under Support the developer. You can cancel at any time in Google Play.</p>

    <h2>Why does a photo show no place?</h2>
    <p>Android hides the place in a shared photo from apps that do not ask for the media location permission. Pure Peek does not ask for it. About this file says when a photo has a place that Android hid. Share a privacy copy (Pro) still takes the place out of the copy that you send.</p>

    <h2>How big a file can it open?</h2>
    <p>We tested a CSV of 500,000 rows (20 MB) and a 52 MB log. Both open, scroll and search.</p>

    <h2>A file opens as bytes</h2>
    <p>Pure Peek shows anything that it cannot read as bytes, with its size and checksum. If you think that it must open, report it with the kind of file. Attach a sample if it holds nothing private.</p>

    <h2>Does it use the internet?</h2>
    <p>No. It has no internet permission, so Android itself stops it from going online. Web pages that it shows load nothing from outside. See the <a href="privacy.html">privacy policy</a>.</p>
""")

page("report.html", "Report a bug", "How to report a Pure Peek bug or ask for a feature on GitHub.", f"""
    <p class="kicker">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p>Did you find something broken, or do you have an idea? Tell us on GitHub. You only need a free GitHub account.</p>
    <div class="grid">
      <div class="card"><h2>Bug report</h2><p>A file opens wrong, looks wrong, or the app crashes.</p><a class="btn main" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card"><h2>Feature request</h2><p>A kind of file, or something that you want Pure Peek to do.</p><a class="btn tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> we read your request first. The title starts with [insider] so it stands out.</p>
    <script>
    document.addEventListener('DOMContentLoaded',function(){{if(!/[?&]insider=1(&|$)/.test(location.search))return;
    var n=document.getElementById('insider');if(n)n.hidden=false;
    document.querySelectorAll('a[href*="/issues/new"]').forEach(function(a){{var t=/feature_request/.test(a.href)?'[insider] [idea] ':'[insider] [bug] ';a.href+='&title='+encodeURIComponent(t)}});
    document.querySelectorAll('a[href^="mailto:"]').forEach(function(a){{a.href+=(a.href.indexOf('?')<0?'?':'&')+'subject='+encodeURIComponent('Insider: ')}})}});
    </script>

    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Read the <a href="faq.html">questions and fixes</a> page.</li>
      <li>Write one problem in each report. This makes it faster to fix.</li>
    </ul>

    <h2>What helps</h2>
    <dl>
      <dt>App version</dt><dd>Settings in Pure Peek, About, the last row.</dd>
      <dt>Phone model and Android version</dt><dd>Android settings, About phone.</dd>
      <dt>The kind of file</dt><dd>The end of its name, like .pdf or .csv, and its size.</dd>
      <dt>Steps</dt><dd>What you did, one step on each line, so that we can do the same.</dd>
      <dt>Expected and actual</dt><dd>What you expected to see, and what happened.</dd>
      <dt>A picture or a sample</dt><dd>A screenshot, a short screen recording, or the file itself if it holds nothing private.</dd>
    </dl>
    <p>Issues on GitHub are public. Before you attach a screenshot or a file, make sure that it shows nothing private.</p>

    <h2>Other ways</h2>
    <p>Do you not want to use GitHub? Write to <span class="mail">support@zanoski.com</span> (<a href="mailto:support@zanoski.com">write an email</a>).</p>
""")


def body(n):
    return (Path(__file__).parent / "src" / f"{n}.body.html").read_text()


page("privacy.html", "Privacy policy", "How Pure Peek handles your data: it has no internet permission, so files you open stay on your phone.", body("privacy"))
page("terms.html", "Terms and conditions", "The terms for using the Pure Peek file viewer app for Android and Mac.", body("terms"))
page("changelog.html", "What's new", "Every version of Pure Peek for Android, newest first, with what each one added or fixed.", body("changelog"))
page("whitepaper.html", "How Pure Peek is built and tested", "Why Pure Peek is built with no internet and no storage permission, what it does better than the usual file viewer, and how it was tested.", body("whitepaper"))
page("mac.html", "Pure Peek for Mac", "Pure Peek for Mac: open any file and see it properly. One price of 2.49 euros, every tool included. No internet.", body("mac"))
