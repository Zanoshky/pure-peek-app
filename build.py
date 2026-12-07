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
    <span class="lic">Guide text and images are shared under CC BY 4.0. The Pure Peek app itself is proprietary.</span>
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
    <p class="lede">Open any file and see it properly: photos at full quality, PDF, CSV and Excel tables, code, logs, Markdown, Word, web pages, books, comics, zip, 7z, RAR and more. Free, no ads, no internet permission. Opening, viewing and reading every file type never needs Pro; the tools are Pro.</p>
    <p><strong>New in 1.35:</strong> Chosen options now show a blue border instead of a tick. Menus mark the chosen row with a border instead of a tick. Restore purchase now says what Google Play answered.</p>
    <p><strong>Since 1.32:</strong> Pro and Insider say why when Google Play has no product in your country, and where Google Play does not work Pure Peek says purchases are not possible. Fixed a rare crash at start on some Android 16 phones. The Language page shrinks a name to fit instead of breaking it inside a word.</p>
    <p><strong>New in 1.28:</strong> Even spacing on every screen: cards, labels and keys sit the same distance apart everywhere.</p>
    <p><strong>Since 1.27:</strong> Screens open faster. Fixed reading of some XML and HTML files.</p>
    <p><strong>Since 1.26:</strong> Copying text from pictures now works again and reads long screenshots and big photos.</p>
    <p><strong>Since 1.25:</strong> Text sizes are simpler and easier to read.</p>
    <p><strong>New in 1.24:</strong> Copy text from pictures: long press a line in a photo. Markdown looks like GitHub: coloured code, alerts, tables, task boxes, footnotes. Mermaid diagrams are drawn in Markdown files.</p>
    <p><strong>Since 1.23:</strong> Settings is tidier: About and widgets have pages of their own, and Privacy, Help and About sit at the end.</p>
    <p><strong>Since 1.22:</strong> Settings, Language: pick the app's language, or follow the phone.</p>
    <p><strong>Since 1.20:</strong> Pure Peek opens OpenDocument files (text, spreadsheets and presentations), PowerPoint and Rich Text (RTF) files, with a card for each slide. Password and signing screens stay out of screenshots, big files use less memory, and a Pro payment that is pending unlocks once it clears. Back and the page title share one row, and text size and speed no longer open popups.</p>
    <p><strong>Since 1.12:</strong> Pure Peek in 12 more languages, text in Greek, Cyrillic and Vietnamese in the app's own fonts, updates that arrive inside the app, Settings and Recent that keep your place, lighter big files, and Insider, an optional monthly way to support it. Since 1.5.16: EPUB and FB2 books, CBZ, CBR and CB7 comics, Word files with their formatting, and 7z, RAR and locked zips free to open. The <a href="cookbook.html">cookbook</a> has short recipes and the <a href="runbook.html">runbook</a> has fixes.</p>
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
    <p>Pure Peek has no file browser of its own and needs no storage permission. Files reach it the ways Android offers:</p>
    <dl>
      <dt>Open with</dt><dd>Tap a file in Files, Gmail, Drive or Downloads. When Android asks which app to use, pick Pure Peek, then Always, so that kind of file opens straight away next time.</dd>
      <dt>Share</dt><dd>Share any file, or several, to Pure Peek from another app.</dd>
      <dt>Open files</dt><dd>On home, opens Android's file picker. Pick one file or many.</dd>
      <dt>Open a folder</dt><dd>Pick a folder once and see its files as a grid or a list, newest first or by name. Open one and step through the rest with Previous file and Next file.</dd>
      <dt>Photos</dt><dd>Opens Android's photo picker.</dd>
      <dt>Recent files</dt><dd>Home lists what you opened lately, and Recent in the bottom bar lists them all, and keeps your place when you come back to it. Turn this off in Settings, Opening files.</dd>
    </dl>
    <p>If another app always opens a kind of file, Settings, Opening files names it and takes you to its info page, where Open by default, Clear defaults hands the choice back.</p>

    <h2>The viewer bar</h2>
    <p>Every file opens with its name, kind and size at the top. The buttons there: Back, Find in this file (where the file has text), About this file, and More. More holds Share, Open with another app and the actions for that kind of file.</p>
    <p>About this file shows the size in bytes, the kind, everything the file says about itself, and a SHA-256 checksum on request.</p>

    <h2>Photos</h2>
    <p>Photos open at full resolution, drawn in tiles, so zooming into a big photo stays sharp. Pinch to zoom, double tap for actual pixels, double tap again to fit. JPEG, PNG, WebP, HEIC, AVIF, GIF, DNG, BMP and more. Ultra HDR and wide colour photos show in full on screens that can.</p>
    <p>About this file lists pixels, megapixels, colour space, camera, lens, exposure, ISO and when it was taken. More has Turn a quarter and Use as wallpaper or contact photo. With Pro, Share a privacy copy sends a copy with the place and camera details taken out and leaves the original alone.</p>
    <p><strong>Copy text from pictures (new in 1.24).</strong> Long press a line of text in a photo to select it. Boxes light up over the picture, then pick Copy, Select all or Done. You can also choose Copy text in picture in More. It is free for everyone and works on the phone with no internet. The Pro tool that reads the text in photos and scans is unchanged.</p>

    <h2>PDF</h2>
    <p>Pages render again at every zoom, so small print stays crisp. More has Go to page, First page, Last page, Copy the text of this page, Print, and on dark looks, Night pages, which shows PDFs as light text on dark. A PDF opens on the page you left it. A locked PDF asks for its password. On a tablet or a wide screen, a page strip sits beside the document.</p>

    <h2>Sign a PDF or a photo (Pro)</h2>
    <p>Signing is part of Pro. Tap the pen in the bar, or More, Sign this PDF or Sign this photo. Choose a signature or draw a new one with your finger, in black or blue ink. On the next screen, drag the signature into place, drag its corner or pinch to change its size, or use Smaller and Bigger. With TalkBack, the signature has Move left, right, up and down actions. Turn pages with the arrows to sign another page. Sign makes a new signed copy: save it to your files, share it, or open it. The file you opened is never changed.</p>
    <p>A PDF keeps everything it had: the signature is added on top as a new part of the file, so any digital signature already in it keeps covering what it covered. A photo is signed at full size and saved again as a JPEG, or as a PNG when it has see through parts, without its location and camera details.</p>
    <p>Your signatures stay on this phone, inside Pure Peek. They are not backed up and do not move to a new phone. See and delete them in Settings, Signatures.</p>

    <h2 id="clean">Share a privacy copy (Pro)</h2>
    <p>Files say more than they show. A photo can hold where it was taken and which phone took it; a Word or Excel file names its author, who last saved it and the company; comments carry names; songs and videos carry tags, places and dates; and a camera file name like PXL_20261030_123456.jpg tells the second it was taken. More, Share a privacy copy makes a copy with all of that taken out and hands it to the app you pick. What the file shows stays exactly the same: no new compression, the same pages, the same sound.</p>
    <ul>
      <li>Photos: JPEG, PNG, WebP, HEIC and AVIF lose GPS, camera, lens, dates, owner and serial fields, XMP, IPTC, comments and content credentials. A JPEG keeps its colour profile and which way up it goes, and an Ultra HDR photo keeps its HDR. A Motion Photo's video is cut off.</li>
      <li>PDF: the copy is written fresh, with no author, creator, producer, dates, XMP or file ID, and no names on comments, and photos placed in it lose their camera details. A digital signature cannot stay valid in a changed file, so the copy leaves it out and says so.</li>
      <li>Word, Excel and PowerPoint (and the LibreOffice formats): author, last saved by, company, manager and dates go, comment and change authors lose their names, the tenant label that Office files can carry goes too, and pictures inside are cleaned like photos.</li>
      <li>Books: an EPUB loses the author, including the sort form of the author's name, and the tool notes that book programs such as calibre leave in the file.</li>
      <li>Songs and videos: MP3 and FLAC lose their tags and cover art, and a FLAC also loses an old ID3v1 or APE tag at its end; MP4, MOV, M4A and 3GP lose their place, tags and dates.</li>
      <li>Zip: every photo, PDF, Office file, song and video inside is cleaned the same way, a zip inside it too, and their names lose their dates. Every file in the copy gets the same date, and the zip loses its comment. Other files go across unchanged; a file that cannot be cleaned is left out, and Pure Peek names it.</li>
      <li>The name: dates and times come out of it, and a camera name becomes photo, video or audio.</li>
    </ul>
    <p>Pro is optional: opening and viewing every file type never needs it. It is one optional purchase through Google Play, and it unlocks every Pro extra that comes later. Get it from the Pro sheet that opens when you choose Share a privacy copy or any other Pro tool, or from Settings, Pro, See what Pro adds, which also has Restore purchase for a new phone. Pro is sold only in the copy from Google Play; a copy from anywhere else opens every file just the same. Pure Peek still has no internet permission, and the copy is made on the phone.</p>

    <h2>Tables</h2>
    <p>CSV, TSV and Excel files open as tables with the header row and the row numbers pinned while you scroll. Tap a column name for Copy the column, and with Pro, Sort smallest to largest, Sort largest to smallest and Column stats (sum, average, smallest, largest, most common values). Excel files with several sheets show a tab for each sheet. More has Copy as CSV for the whole table, and a switch for files whose first row is data, not names; Settings sets the default.</p>

    <h2>Text, code and documents</h2>
    <p>Text, logs and code open with line numbers and wrap; both can be turned off in Settings. JSON has As saved and Tidy tabs, Markdown has Formatted and Source (new in 1.24: Markdown looks like GitHub, see below), and Word documents open with their formatting: headings, lists, tables, pictures and footnotes, flowing like a book. Bigger text and Smaller text are in More. Big files open fast: only the lines on screen are drawn, and a 52 MB log searches in a moment.</p>
    <p><strong>Markdown looks like GitHub (new in 1.24).</strong> Code is coloured and has a language label. Alerts (NOTE, TIP, IMPORTANT, WARNING and CAUTION) stand out. Tables have aligned columns and striped rows. Task boxes, footnotes, front matter, details blocks and kbd keys all show. Mermaid diagrams in a Markdown file (flowcharts, sequence diagrams, pie charts and more) are drawn as pictures, on the phone, with nothing loaded from outside. Mermaid is MIT licensed.</p>
    <p>PowerPoint, OpenDocument and Rich Text (RTF) files open as readable pages. A presentation shows a card for each slide, with Previous slide and Next slide, the slide number, and a key to copy the text of a slide. A file with the wrong name, like a picture saved as .bin, opens as what it really is, with a note. Anything Pure Peek cannot show opens as bytes.</p>

    <h2>Find</h2>
    <p>Find in this file works in text, code, tables and PDFs. Matches are marked, the current one stands out, and Previous match and Next match step through them. The count stops at 20,000 and shows 20,000+.</p>

    <h2>Web pages and SVG</h2>
    <p>HTML files and SVG drawings show inside the app with scripts off. Nothing outside the file is loaded, so a page cannot call home. Copy the source is in More.</p>

    <h2>Archives, audio, video and fonts</h2>
    <dl>
      <dt>Zip, tar, 7z and RAR</dt><dd>Walk the folders inside a zip, tar, tar.gz, tgz, 7z or RAR, or a zip locked with a password, and tap any file to open it, without unpacking the rest. Opening any file inside is free, locked ones too. A single .gz file, like a packed log, opens as the file inside. A tar has no table of contents, so a big tar.gz takes a moment to list. A big archive from shared storage is copied inside Pure Peek before it opens, which takes a moment.</dd>
      <dt>Audio and video</dt><dd>Play and pause, a seek bar, Back 10 seconds and On 10 seconds, speed, and Repeat. Audio shows its cover art and tags.</dd>
      <dt>Fonts</dt><dd>A sample at every size and a box to try your own words.</dd>
    </dl>

    <h2 id="books">Books and comics</h2>
    <p>EPUB and FB2 books open as a flowing page, one chapter at a time. Swipe or tap either side to turn the page, or scroll. Contents lists the chapters, and Previous chapter and Next chapter step through them. Pure Peek keeps your text size, night pages and your place in each book. Links inside the book work; a link to the web asks first. Books with DRM, MOBI and AZW3 do not open.</p>
    <p>CBZ, CBR and CB7 comics show their pictures as pages, in name order, swiped like photos. Past the last page the swipe goes on to the next file in the folder. Reading books and comics is free; Read aloud is Pro.</p>

    <h2 id="pro">What Pro adds</h2>
    <p>Opening and viewing every file type never needs Pro. The tools are Pro: signing, sorting a table and column stats, and everything below. Everything is made on this phone, and the files you pick are never changed.</p>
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
    <p>One payment, yours for good. No account. A control that needs Pro says (Pro) after its name and opens the Pro sheet.</p>

    <h2>Settings</h2>
    <p>Settings is the last item of the bottom bar, after Home and Recent. Each row opens a small page; Back returns to Settings, at the place you left it. Widget and About open pages of their own, and Privacy, Help and About sit at the end. Language lists every language Pure Peek has: tap one to use it in the app, or Follow the phone to use the phone's language again.</p>
    <dl>
      <dt>Look</dt><dd>Follow the phone, Default Light, Default Dark or Black. Follow the phone uses Default Light by day and Default Dark at night.</dd>
      <dt>Text and tables</dt><dd>Text size, wrap long lines, line numbers, and whether a table's first row holds the column names.</dd>
      <dt>Books, sound and Read aloud</dt><dd>Book text size, Turn pages in books, Night pages, Play again from the start for video and audio, and the speed and voice of Read aloud (Pro).</dd>
      <dt>Opening files</dt><dd>Which app opens PDFs now, how to make Pure Peek the one, folders as a grid or a list and newest first or by name, and Remember recent files; turning it off forgets the list at once.</dd>
      <dt>Signatures</dt><dd>Draw a new signature, and see or delete the ones you keep. Signing with them is part of Pro.</dd>
      <dt>Widget</dt><dd>Opens a page with the widgets and how to add them: Open files, Open a folder and Photos in one tap on the home screen.</dd>
      <dt>Privacy</dt><dd>The promises, every permission Pure Peek has and why: Google Play billing for Pro, and the foreground service and media playback that let Read aloud (Pro) keep reading with the screen off, what happens to your files, and the privacy policy.</dd>
      <dt>Pro</dt><dd>See what Pro adds, buy it once, or Restore purchase.</dd>
      <dt>Help and feedback</dt><dd>How to open files, this guide, the report page, the privacy policy and the credits.</dd>
      <dt>Support the developer</dt><dd>If Pure Peek helps you, you can support it. Insider is an optional subscription, 0.99 a month through Google Play, that pays for bug fixes and new file formats. Insiders get new features first, their requests read first, and an Insider mark in About. Once you subscribe, the row says thank you and opens Google Play, where you cancel any time.</dd>
      <dt>More apps</dt><dd>The other apps from Zanoshky.</dd>
      <dt>About</dt><dd>The last row. It opens a page with the version of Pure Peek you have, and the Insider mark with its month for an Insider.</dd>
    </dl>

    <h2 id="updates">Updates</h2>
    <p>When Google Play has a new version, Pure Peek can fetch it while you keep reading. A bar above the bottom bar then says a new version is ready; tap Restart to use it. It takes a moment.</p>

    <h2>Languages</h2>
    <p>Pure Peek speaks English, German, Spanish, French, Portuguese, Russian, Turkish, Hindi, Indonesian, Japanese and Korean, and since 1.12 also Italian, Dutch, Polish, Czech, Swedish, Romanian, Hungarian, Greek, Ukrainian, Vietnamese, Thai and Chinese. It follows the phone's language until you pick one: Settings, Language shows every language, and Follow the phone puts it back. Greek, Cyrillic and Vietnamese text shows in the app's own fonts.</p>

    <h2>Accessibility</h2>
    <p>Every control has a TalkBack label, touch targets are at least 48 dp, text grows with the phone's text size up to 200 percent, and text keeps a 7 to 1 contrast in every look.</p>
""")

page("cookbook.html", "Cookbook", "Short Pure Peek recipes: open PDFs by default, read a book or a comic, look inside a RAR, privacy copies, signing, black out and more.", """
    <p class="kicker">Cookbook</p>
    <h1>Short recipes</h1>
    <p>A few taps each. Recipes marked Pro need Pro; the rest are free.</p>

    <h2>Open every PDF in Pure Peek</h2>
    <ol><li>Tap a PDF in Files, Gmail or Downloads.</li><li>When Android asks, pick Pure Peek, then Always.</li><li>Another app took it? Settings, Opening files names it; open its info page and Clear defaults.</li></ol>

    <h2>Read a book</h2>
    <ol><li>Open an EPUB or FB2 file with Pure Peek.</li><li>Swipe or tap the sides to turn pages. Contents jumps to a chapter.</li><li>Close it any time. It opens again on the same page.</li></ol>

    <h2>Read a comic</h2>
    <ol><li>Open Pure Peek, Open a folder, and pick the folder with your CBZ or CBR files.</li><li>Open the first one and swipe. After the last page, the next comic starts.</li></ol>

    <h2>Look inside a RAR or a 7z</h2>
    <ol><li>Open the archive with Pure Peek.</li><li>Walk its folders and tap a file to see it.</li><li>Locked? Tap Type the password; even a locked 7z opens for free.</li></ol>

    <h2>Send a photo without the place (Pro)</h2>
    <ol><li>Open the photo, then More, Share a privacy copy.</li><li>Pick the app to send it with. Your photo is left as it was.</li></ol>

    <h2>Sign a PDF (Pro)</h2>
    <ol><li>Open the PDF and tap the pen, or More, Sign this PDF.</li><li>Pick or draw a signature, drag it into place, then Sign.</li><li>Save, share or open the signed copy.</li></ol>

    <h2>Black out a phone number (Pro)</h2>
    <ol><li>Open the PDF or photo, then More, Find and black out.</li><li>Pick phone numbers, or type the words to find.</li><li>Check the boxes and save the copy. What was under them is gone.</li></ol>

    <h2>Get the text out of a scan (Pro)</h2>
    <ol><li>Open the photo or scanned PDF.</li><li>More, Read the text in this photo, or Read the text in this page (for scans).</li><li>Copy it. It is read on the phone, with no internet.</li></ol>

    <h2>Copy text from a photo</h2>
    <ol><li>Open the photo and long press a line of text in it.</li><li>Boxes show over the picture. Tap Select all to pick every line.</li><li>Tap Copy, then Done. Or use More, Copy text in picture.</li></ol>
    <p>Free, on the phone, with no internet.</p>

    <h2>See a Mermaid diagram in Markdown</h2>
    <ol><li>Open a Markdown file with a mermaid code block.</li><li>On the Formatted tab, the diagram is drawn as a picture. Source shows the text.</li></ol>

    <h2>Listen to a document (Pro)</h2>
    <ol><li>Open a text, Markdown, Word file, book or PDF.</li><li>More, Read aloud. It keeps reading with the screen off.</li></ol>

    <h2>Support Pure Peek monthly</h2>
    <ol><li>Settings, Support the developer.</li><li>Tap Insider. Google Play shows the price and how to cancel.</li></ol>
    <p>Optional. Insiders get new features first and their requests read first. Tap the row again to manage or cancel it.</p>
""")

page("runbook.html", "Runbook", "When something in Pure Peek goes wrong: the Open with list, files opening as bytes, big archives, books that will not open, Pro and the subscription.", """
    <p class="kicker">Runbook</p>
    <h1>When something goes wrong</h1>
    <p>What you see, why it happens, and what fixes it. More answers are in the <a href="faq.html">questions</a>.</p>

    <h2>Pure Peek is not in Open with</h2>
    <p>Another app is set to always open that kind of file, so Android does not ask.</p>
    <ol><li>Settings, Opening files in Pure Peek names the app.</li><li>Open its info page, Open by default, Clear defaults.</li><li>Tap the file again and pick Pure Peek, Always.</li></ol>

    <h2>A file opens as bytes</h2>
    <p>Pure Peek does not know the format, or the file is damaged. It still shows the size and the checksum.</p>
    <ol><li>Check the name ending: a file with the wrong ending opens as what it really is, with a note.</li><li>Report it with the kind of file, and a sample if it holds nothing private.</li></ol>

    <h2>A book will not open</h2>
    <p>Books with DRM, and MOBI and AZW3 files, cannot be read. An EPUB without its list of contents cannot either.</p>
    <ol><li>Get a DRM free EPUB from the shop, or convert the book on a computer.</li></ol>

    <h2>A big archive is slow to open</h2>
    <p>A 7z, a RAR or a locked zip has to be read from a real file. One from shared storage is copied inside Pure Peek first.</p>
    <ol><li>Wait for the copy; it happens once each time you open it.</li></ol>

    <h2>A RAR or comic says it is locked</h2>
    <p>Some RAR files hide even their file names behind a password, and a locked comic does not ask for one.</p>
    <ol><li>Unpack it on a computer, or ask the sender for a version without a password.</li></ol>

    <h2>A photo shows no place</h2>
    <p>Android hides the place from apps without the media location permission, and Pure Peek does not ask for it. About this file says when this happened.</p>

    <h2>Read aloud stops</h2>
    <p>Read aloud uses the phone's voice engine. A PDF needs Android 15 or newer for its page text.</p>
    <ol><li>Android settings, Text to speech: check a voice is installed and try Play there.</li></ol>

    <h2>Pro is missing on a new phone</h2>
    <ol><li>Sign in to Google Play with the account that bought it.</li><li>Settings, Pro, See what Pro adds, then Restore purchase.</li><li>Since 1.35 it says what Google Play answered, so you can tell whether Google Play found no Pro on this account or could not be reached.</li></ol>

    <h2>Pro says it needs the Google Play version</h2>
    <p>Pro is sold only in the copy of Pure Peek from Google Play. A copy from anywhere else opens every file, but cannot sell Pro.</p>
    <ol><li>Install Pure Peek from Google Play, then buy Pro or Restore purchase there.</li></ol>

    <h2>A bar says a new version is ready</h2>
    <p>Google Play fetched an update while you used the app.</p>
    <ol><li>Tap Restart. Pure Peek closes and opens again on the new version.</li></ol>

    <h2>The subscription will not start</h2>
    <p>Insider runs through Google Play. With no account on the phone, an old Play Store, or a copy not from Google Play, it cannot start.</p>
    <ol><li>Open the Play Store once and check you are signed in.</li><li>Update Pure Peek and the Play Store, then try the row again.</li></ol>
    <p>To cancel: tap the same row, or Play Store, your profile, Payments and subscriptions.</p>
""")

page("faq.html", "Questions", "Answers to common questions about Pure Peek, and what to try when something does not work.", f"""
    <p class="kicker">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>Pure Peek is not in the Open with list</h2>
    <p>Another app may be set to always open that kind of file. Open Android settings, Apps, that app, Open by default, and tap Clear defaults. Next time you tap a file, Android asks again. Settings, Opening files in Pure Peek names the app that opens PDFs now.</p>

    <h2>Can I copy text from a photo?</h2>
    <p>Yes, free. Long press a line of text in the photo, or choose Copy text in picture in More. It works on the phone with no internet. Reading all the text in a photo or a scan at once is the Pro tool.</p>

    <h2>Does a Mermaid diagram load anything from the internet?</h2>
    <p>No. Mermaid diagrams in Markdown files are drawn on the phone, and nothing is loaded from outside. Mermaid is MIT licensed.</p>

    <h2>Can it edit files?</h2>
    <p>No. Pure Peek only shows files and never changes or resaves them. The Pro tools, like signing, make a new copy and leave the original alone.</p>

    <h2>What is free and what is Pro?</h2>
    <p>Opening and viewing every file type is free and never needs Pro. The tools are Pro: signing PDFs and photos, sorting a table and its column stats, black out, privacy copies and the rest under <a href="guide.html#pro">What Pro adds</a>.</p>

    <h2>What is Insider?</h2>
    <p>An optional subscription, 0.99 USD or EUR a month, for those who want to help more. It pays for bug fixes and new file formats. Insiders get new features before everyone else (each one opens to every user on a set date), their bug reports and ideas read first, and an Insider mark in About with their date. Nothing free or in Pro ever moves behind it. Find it in Settings, under Support the developer. Cancel any time in Google Play.</p>

    <h2>Why can I not see where a photo was taken?</h2>
    <p>Android hides the place in a shared photo from apps that do not ask for the media location permission, and Pure Peek does not ask for it. About this file says when a photo has a place that Android hid. Share a privacy copy (Pro) still takes it out of the copy you send.</p>

    <h2>How big a file can it open?</h2>
    <p>We tested a CSV of 500,000 rows (20 MB) and a 52 MB log. Both open, scroll and search.</p>

    <h2>A file opens as bytes</h2>
    <p>Pure Peek shows anything it cannot read as bytes, with its size and checksum. If you think it should open, report it with the kind of file, and attach a sample if it holds nothing private.</p>

    <h2>Does it use the internet?</h2>
    <p>No. It has no internet permission, so Android itself stops it from going online. Web pages it shows load nothing from outside. See the <a href="privacy.html">privacy policy</a>.</p>
""")

page("report.html", "Report a bug", "How to report a Pure Peek bug or ask for a feature on GitHub.", f"""
    <p class="kicker">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p>Found something broken, or have an idea? Tell us on GitHub. A free GitHub account is all you need.</p>
    <div class="grid">
      <div class="card"><h2>Bug report</h2><p>A file opens wrong, looks wrong, or the app crashes.</p><a class="btn main" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card"><h2>Feature request</h2><p>A kind of file or something you would like Pure Peek to do.</p><a class="btn tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> your request is read first. The title starts with [insider] so it stands out.</p>
    <script>
    document.addEventListener('DOMContentLoaded',function(){{if(!/[?&]insider=1(&|$)/.test(location.search))return;
    var n=document.getElementById('insider');if(n)n.hidden=false;
    document.querySelectorAll('a[href*="/issues/new"]').forEach(function(a){{var t=/feature_request/.test(a.href)?'[insider] [idea] ':'[insider] [bug] ';a.href+='&title='+encodeURIComponent(t)}});
    document.querySelectorAll('a[href^="mailto:"]').forEach(function(a){{a.href+=(a.href.indexOf('?')<0?'?':'&')+'subject='+encodeURIComponent('Insider: ')}})}});
    </script>

    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If yours is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a> page.</li>
      <li>One problem per report makes it faster to fix.</li>
    </ul>

    <h2>What helps</h2>
    <dl>
      <dt>App version</dt><dd>Settings in Pure Peek, About, the last row.</dd>
      <dt>Phone model and Android version</dt><dd>Android settings, About phone.</dd>
      <dt>The kind of file</dt><dd>Its name ending, like .pdf or .csv, and its size.</dd>
      <dt>Steps</dt><dd>What you did, one step per line, so we can do the same.</dd>
      <dt>Expected and actual</dt><dd>What you thought would happen, and what happened.</dd>
      <dt>A picture or a sample</dt><dd>A screenshot, a short screen recording, or the file itself if it holds nothing private.</dd>
    </dl>
    <p>Issues on GitHub are public. Before you attach a screenshot or a file, make sure it shows nothing private.</p>

    <h2>Other ways</h2>
    <p>Prefer not to use GitHub? Write to <span class="mail">support@zanoski.com</span> (<a href="mailto:support@zanoski.com">write an email</a>).</p>
""")


def body(n):
    return (Path(__file__).parent / "src" / f"{n}.body.html").read_text()


page("privacy.html", "Privacy policy", "How Pure Peek handles your data: it has no internet permission, so files you open stay on your phone.", body("privacy"))
page("terms.html", "Terms and conditions", "The terms for using the Pure Peek file viewer app for Android and Mac.", body("terms"))
page("changelog.html", "What's new", "Every version of Pure Peek for Android, newest first, with what each one added or fixed.", body("changelog"))
page("whitepaper.html", "How Pure Peek is built and tested", "Why Pure Peek is built with no internet and no storage permission, what it does better than the usual file viewer, and how it was tested.", body("whitepaper"))
page("mac.html", "Pure Peek for Mac", "Pure Peek for Mac: open any file and see it properly. One price of 2.49 euros, every tool included. No internet.", body("mac"))
