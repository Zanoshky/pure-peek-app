#!/usr/bin/env python3
"""Builds the guide pages and docs/style.css (css/tokens.css, then css/guide.css) from the bodies below.
Run after any edit and commit docs/. Fails on any dash."""
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/pure-peek-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.purepeek&amp;referrer=utm_source%3Dpurepeek-guide%26utm_medium%3Dgithub%26utm_campaign%3Dpure-peek-2026-11"
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("report.html", "Report a bug")]


def page(name, title, desc, body, full_title=None):
    full_title = full_title or f"{title} · Pure Peek user guide"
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
<title>{full_title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{full_title}">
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


page("index.html", "Home", "Pure Peek is an offline file viewer for Android 10 and up. It opens PDF, photos, CSV, Excel, books, code and archives. No internet permission, no ads.", f"""
    <p class="kicker">User guide</p>
    <h1>Pure Peek</h1>
    <p class="lede">Pure Peek is an offline file viewer for Android 10 and up. It is for anyone who opens PDF files, photos, CSV and Excel tables, code, books or archives and wants to see them at once. Viewing is free. Pro is one optional payment for tools such as signing, merging and blacking out, and Insider is an optional paid plan. Pure Peek has no ads, no account, no internet permission and no storage permission. Your original file is never changed. <a href="{PLAY}">Get it on Google Play</a>.</p>
    <p class="lede">Open any file and see it properly. Photos show at full quality. PDF files, CSV tables and Excel tables open too. Code, logs, Markdown, Word, web pages, books, comics, zip, 7z, RAR and more also open. Pure Peek is free. It has no ads. It has no internet permission. You never need Pro to open, view or read a file of any type. The tools are Pro.</p>
    <p>The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> has fixes. <a href="changelog.html">What's new</a> lists every version.</p>
    <div class="shots">
      <figure><img src="img/photo.webp" srcset="img/photo-270.webp 270w, img/photo.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="Pure Peek shows a photo of Lake Bled." width="540" height="1200" fetchpriority="high"><figcaption>A photo</figcaption></figure>
      <figure><img src="img/table.webp" srcset="img/table-270.webp 270w, img/table.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="Pure Peek shows a CSV of expenses as a table. The header row and the row numbers stay pinned." width="540" height="1200" loading="lazy"><figcaption>A CSV as a table</figcaption></figure>
      <figure><img src="img/pdf.webp" srcset="img/pdf-270.webp 270w, img/pdf.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="A trip plan PDF. It has a photo and a route table." width="540" height="1200" loading="lazy"><figcaption>A PDF</figcaption></figure>
      <figure><img src="img/details.webp" srcset="img/details-270.webp 270w, img/details.webp 540w" sizes="(max-width: 860px) 45vw, 260px" alt="The details sheet of a photo. It shows pixels, colour, camera and exposure." width="540" height="1200" loading="lazy"><figcaption>About this file</figcaption></figure>
    </div>
    <div class="cta">
      <a class="btn main" href="guide.html">Read the guide</a>
      <a class="btn tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <h2>Recent changes</h2>
    <p>The full list is on <a href="changelog.html">What's new</a>.</p>
    <p><strong>New in 1.54:</strong> Pure Peek has a new light look in clear blue and white. Settings pages open with a question. Tap the question to read the answer. Settings rows are a name and one short line. Sound and video have a new player. It plays the subtitles that are inside a video. A sound goes on where you stopped. Pro adds an equalizer, skip silence, louder sound, even loudness, pitch, bookmarks, repeat a part and cutting a part out. Pro Read aloud has natural voices that Google Play downloads. Text and code sizes go from 8 to 20. Tidy JSON indents with spaces or tabs. Help has Share debug bundle. A bought plan says Unlocked. Thank you. Fixes: after you stop a sound in the notification, the keys of the player work again. The Language page shows at once on a phone with the same language. Restore purchase no longer says that an Insider Lifetime owner has no Pro. A voice download that stops leaves the space free.</p>
    <p><strong>New in 1.48:</strong> Text files and photo details with a very long line no longer freeze the app. Such a text file shows without wrapping.</p>
    <p><strong>New in 1.47:</strong> Fixed a rare crash when you left the app while a sheet was closing.</p>
    <p><strong>New in 1.46:</strong> Every row in Settings now shows its icon.</p>
    <p><strong>New in 1.44:</strong> Pure Peek opens JPEG XL, QOI, animated PNG and camera raw photos. A camera raw file shows the preview picture that the camera saved in it. Photos have a slideshow, a zoom that stays, sharp pixels and motion photos. They also show QR codes, photo spheres and all hidden details. Video has speed, gestures and subtitles. Sound files play with the screen off. Pro adds a photo editor, collages and shrink to a file size.</p>
    <p><strong>New in 1.43:</strong> Every warning and choice opens in a drawer at the bottom of the screen. Version 1.45 has fixes and no new feature.</p>
    <p><strong>New in 1.42:</strong> Nothing shows through the buttons at the bottom of the screen. Icons stay readable in dark mode on every phone.</p>
    <p><strong>New in 1.41:</strong> Settings has one More apps row. It says Other apps by Zanoshky and opens the list of our apps on its own page.</p>
    <p><strong>New in 1.40:</strong> Insider Lifetime. It is one payment of 19.99 and it is not a subscription. It unlocks Insider and Pro for good.</p>
    <p><strong>Since 1.39:</strong> Markdown tables show as real tables. They have grid lines, a header row and cells that wrap. A system restart does not count as an app crash. Your setup stays as it is. Settings choices open in a tidy drawer. Pages are shorter. Results show on the page. No pop up messages appear. More apps lists all our apps. A purchase unlocks the page you are on at once. About shows when your plan began.</p>
    <p><strong>Since 1.35:</strong> A chosen option has a blue border, not a tick. Menus mark the chosen row with a border. They do not use a tick. Restore purchase now says what Google Play answered.</p>
    <p><strong>Since 1.32:</strong> If Google Play has no product in your country, Pro and Insider say why. If Google Play does not work in your country, Pure Peek says that purchases are not possible. We fixed a rare crash at start on some Android 16 phones. The Language page makes a name smaller to fit. It does not break a name inside a word.</p>
    <p><strong>New in 1.28:</strong> Every screen has even spacing. Cards, labels and keys are the same distance apart on every screen.</p>
    <p><strong>Since 1.27:</strong> Screens open faster. We fixed how some XML and HTML files are read.</p>
    <p><strong>Since 1.26:</strong> Copy text from pictures works again. It also reads long screenshots and big photos.</p>
    <p><strong>Since 1.25:</strong> Text sizes are simpler. They are easier to read.</p>
    <p><strong>New in 1.24:</strong> Copy text from pictures. Long press a line in a photo. Markdown looks like GitHub. It has coloured code, alerts, tables, task boxes and footnotes. Pure Peek draws Mermaid diagrams in Markdown files.</p>
    <p><strong>Since 1.23:</strong> Settings is tidier. About and widgets have their own pages. Privacy, Help and About are at the end.</p>
    <p><strong>Since 1.22:</strong> Settings, Language: Pick the language of the app. Or follow the phone.</p>
    <p><strong>Since 1.20:</strong> Pure Peek opens OpenDocument files (text, spreadsheets and presentations), PowerPoint files and Rich Text (RTF) files. It shows a card for each slide. Password and signing screens stay out of screenshots. Big files use less memory.</p>
    <p>A pending Pro payment unlocks Pro when it clears. Back and the page title share one row. Text size and speed no longer open popups.</p>
    <p><strong>Since 1.12:</strong> Pure Peek has 12 more languages. Text in Greek, Cyrillic and Vietnamese uses the fonts of the app. Updates arrive inside the app. Settings and Recent keep your place. Big files are lighter.</p>
    <p>Insider is an optional monthly way to support the app. Since 1.5.16: EPUB and FB2 books, CBZ, CBR and CB7 comics, Word files with their formatting, and 7z, RAR and locked zips are free to open. The <a href="cookbook.html">cookbook</a> has short recipes. The <a href="runbook.html">runbook</a> has fixes.</p>
""", full_title="Pure Peek: offline file viewer for Android (PDF, CSV, photos, archives)")
page("guide.html", "Guide", "Use this guide to learn Pure Peek. It covers opening files, photos, PDF, tables, text and code, web pages, zip and tar, audio, video, fonts and settings.", """
    <p class="kicker">Guide</p>
    <h1>How Pure Peek works</h1>

    <h2>Open a file</h2>
    <p>Pure Peek has no file browser. It does not need the storage permission. Android gives these ways to send files to Pure Peek:</p>
    <dl>
      <dt>Open with</dt><dd>Tap a file in Files, Gmail, Drive or Downloads. When Android asks which app to use, tap Pure Peek, then Always. The next time, that kind of file opens at once.</dd>
      <dt>Share</dt><dd>Share one file or more files from another app to Pure Peek.</dd>
      <dt>Open files</dt><dd>On home, Open files opens the file picker of Android. Pick one file or many files.</dd>
      <dt>Open a folder</dt><dd>Pick a folder once. Pure Peek shows its files as a grid or a list. The files are sorted newest first or by name. Open one file. Then use Previous file and Next file to go through the rest.</dd>
      <dt>Photos</dt><dd>Photos opens the photo picker of Android.</dd>
      <dt>Recent files</dt><dd>Home lists the files that you opened recently. Recent, in the bottom bar, lists all of them. It keeps your place when you come back. To turn this off, go to Settings, Opening files.</dd>
    </dl>
    <p>Sometimes, another app always opens one kind of file. In that case, Settings, Opening files names that app. It takes you to the info page of that app. On that page, see Open by default. Tap Clear defaults to give the choice back to you.</p>

    <h2>The viewer bar</h2>
    <p>Every file opens with its name, kind and size at the top. The bar has these buttons: Back, Find in this file (if the file has text), About this file and More. More has Share, Open with another app and the actions for that kind of file.</p>
    <p>About this file shows the size in bytes and the kind. It shows all the data that the file gives about itself. It can also show a SHA-256 checksum. Ask for it.</p>

    <h2>Photos</h2>
    <p>Photos open at full resolution. Pure Peek draws them in tiles. A big photo stays sharp when you zoom in. Pinch to zoom. Double tap for actual pixels.</p>
    <p>Double tap again to fit. These formats include JPEG, PNG, animated PNG, WebP, HEIC, AVIF, GIF, JPEG XL, QOI, BMP and more. Camera raw files (ARW, CR2, CR3, NEF, NRW, ORF, RW2, RAF, PEF, SRW and DNG) show the preview picture that the camera saved in the file. They do not show the raw sensor data. Ultra HDR photos and wide colour photos show in full. This needs a screen that can show them.</p>
    <p>About this file lists the pixels, megapixels, colour space, camera, lens, exposure, ISO and time of the shot. More has Turn a quarter and Use as wallpaper or contact photo. With Pro, Share a privacy copy sends a copy without the place and camera details. The original does not change.</p>
    <p><strong>Photo extras (new in 1.44).</strong> Small keys can show on a photo, when the photo has what they need:</p>
    <ul>
      <li><strong>Look around</strong>: a photo sphere. Drag to look around. Pinch to zoom. Tilt can turn on and off.</li>
      <li><strong>Motion</strong>: the short video inside a motion photo. Sound can be on or off. A key stops it.</li>
      <li><strong>Panorama</strong>: a wide photo. The key fits it to the screen or fills the height.</li>
      <li><strong>QR code</strong>: Pure Peek finds QR codes in the photo. A link shows as text. Pure Peek never goes online. Open in browser is your choice.</li>
    </ul>
    <p>About this file has two more parts. Hidden data lists what a privacy copy of the photo would take out, such as the place, camera, dates, owner and serial numbers. It lists JPEG, PNG and WebP photos only. All details shows every tag that the photo carries, as written in the file. A very long value shows only its start (1.48).</p>
    <p>With more than one file open, More has Slideshow. You pick the seconds on each photo, whether it starts again at the end, and whether the screen stays on. A tap or Back stops it. In Settings, Photos, you can turn on: Keep zoom and place when stepping, Always show sharp pixels, Volume keys step through photos, and A tap keeps the slideshow going. All four are off until you turn them on. Pro saves the clip of a motion photo as MP4, or saves the still only.</p>
    <p><strong>Copy text from pictures (new in 1.24).</strong> Long press a line of text in a photo to select it. Boxes light up over the picture. Then pick Copy, Select all or Done. You can also choose Copy text in picture in More.</p>
    <p>Copy text from pictures is free for everyone. It works on the phone without internet. The Pro tool that reads the text in photos and scans does not change.</p>

    <h2>PDF</h2>
    <p>Pages render again at every zoom. Small print stays crisp. More has Go to page, First page, Last page, Copy the text of this page and Print. On dark looks, More also has Night pages. Night pages show PDFs as light text on dark. A PDF opens on the page where you left it. A locked PDF asks for its password. On a tablet or a wide screen, a page strip sits beside the document.</p>

    <h2>Sign a PDF or a photo (Pro)</h2>
    <p>Pro includes the sign tool. Tap the pen in the bar. Or go to More, then Sign this PDF or Sign this photo. Choose a signature, or draw a new one with your finger in black or blue ink.</p>
    <p>On the next screen, drag the signature into place. To change its size, drag its corner, pinch or use Smaller and Bigger. With TalkBack, the signature has these actions: Move left, right, up and down. To sign another page, turn pages with the arrows. Sign it the same way.</p>
    <p>Sign makes a new signed copy. Save it to your files, share it or open it. The file that you opened does not change.</p>
    <p>A PDF keeps all its content. Pure Peek adds the signature on top as a new part of the file. An existing digital signature still covers what it covered. Pure Peek signs a photo at full size. It saves the photo again as a JPEG. If the photo has see through parts, it saves a PNG instead. The copy leaves out the place and camera details.</p>
    <p>Your signatures stay on this phone, inside Pure Peek. They are not in backups. They do not move to a new phone. To see and delete them, go to Settings, Signatures.</p>

    <h2 id="clean">Share a privacy copy (Pro)</h2>
    <p>Files hold more data than they show. A photo can hold the place of the shot and the phone that took it. A Word or Excel file names its author, the person who saved it last and the company. Comments carry names. Songs and videos carry tags, places and dates. A camera file name like PXL_20261030_123456.jpg shows the second of the shot.</p>
    <p>Tap More, then Share a privacy copy. Pure Peek makes a copy with all of that data taken out. Then it gives the copy to the app that you pick. What the file shows stays the same. There is no new compression. The pages and the sound do not change.</p>
    <ul>
      <li>Photos: JPEG, PNG, WebP, HEIC and AVIF lose these fields: GPS, camera, lens, dates, owner and serial. They also lose XMP, IPTC, comments and content credentials. A JPEG keeps its colour profile and its orientation. An Ultra HDR photo keeps its HDR. The tool cuts off the video of a Motion Photo.</li>
      <li>PDF: Pure Peek writes a new copy. The copy has no author, creator, producer, dates, XMP or file ID. Comments have no names. Photos in the PDF lose their camera details. A digital signature cannot stay valid in a changed file. So the copy leaves it out and says so.</li>
      <li>Word, Excel and PowerPoint (and the LibreOffice formats): The copy loses the author, last saved by, company, manager and dates. Comments and changes lose the names of their authors. The copy also loses the tenant label that Office files can carry. Pure Peek cleans the pictures inside the same way as photos.</li>
      <li>Books: An EPUB loses the author and the sort form of the author name. The tool also tells you about notes. Book programs such as calibre leave these notes in the file.</li>
      <li>Songs and videos: MP3 and FLAC lose their tags and cover art. A FLAC also loses an old ID3v1 or APE tag at its end. MP4, MOV, M4A and 3GP lose their place, tags and dates.</li>
      <li>Zip: Pure Peek cleans every photo, PDF, Office file, song and video inside the zip in the same way. It also cleans a zip inside the zip. The names of the files lose their dates. Every file in the copy gets the same date. The zip loses its comment. Other files pass through unchanged. If Pure Peek cannot clean a file, it leaves the file out and names the file.</li>
      <li>The name: Pure Peek removes dates and times from the name. A camera name becomes photo, video or audio.</li>
    </ul>
    <p>Pro is optional. You never need it to open or view a file of any type. Pro is one purchase. You buy it through Google Play. It unlocks every Pro extra that comes later.</p>
    <p>To get Pro, use the Pro sheet. The sheet opens when you choose Share a privacy copy or any other Pro tool. You can also go to Settings, Pro, See what Pro adds. That page also has Restore purchase for a new phone.</p>
    <p>Only the copy from Google Play sells Pro. A copy of the app from another source opens every file in the same way. Pure Peek still has no internet permission. The phone makes the copy.</p>

    <h2>Tables</h2>
    <p>CSV, TSV and Excel files open as tables. The header row and the row numbers stay pinned while you scroll. Tap a column name to open Copy the column. With Pro, you also get Sort smallest to largest, Sort largest to smallest and Column stats. Column stats shows the sum, average, smallest, largest and most common values.</p>
    <p>An Excel file with several sheets shows a tab for each sheet. More has Copy as CSV for the whole table. It also has a switch for files where the first row is data, not names. Settings sets the default value.</p>

    <h2>Text, code and documents</h2>
    <p>Text, logs and code open with line numbers and wrap. You can turn off both in Settings. The text size is 8, 10, 12, 14, 16, 18 or 20. Tidy JSON indents with spaces or tabs of 2, 3, 4 or 8. Tabs land on real tab stops (1.52). A file with a line longer than 30,000 characters always opens without wrap (1.48). JSON has the tabs As saved and Tidy. Markdown has the tabs Formatted and Source. This is new in 1.24: Markdown looks like GitHub. See below.</p>
    <p>Word documents open with their formatting. This includes headings, lists, tables, pictures and footnotes. The text flows like a book. Bigger text and Smaller text are in More. Big files open fast. Pure Peek draws only the lines on screen. A search of a 52 MB log takes a moment.</p>
    <p><strong>Markdown looks like GitHub (new in 1.24).</strong> Code has colour and a language label. Alerts (NOTE, TIP, IMPORTANT, WARNING and CAUTION) stand out. Pure Peek draws tables as real tables. This is new in 1.39. They have grid lines, a header row and cells that wrap. Task boxes, footnotes, front matter, details blocks and kbd keys all show.</p>
    <p>Pure Peek draws Mermaid diagrams in a Markdown file as pictures on the phone. These include flowcharts, sequence diagrams, pie charts and more. Nothing loads from outside. Mermaid is MIT licensed.</p>
    <p>PowerPoint, OpenDocument and Rich Text (RTF) files open as readable pages. A presentation shows a card for each slide. The card has Previous slide and Next slide. It also shows the slide number. A key copies the text of a slide. A file with the wrong name opens as what it really is. For example, a picture saved as .bin opens as a picture. A note tells you so. If Pure Peek cannot show a file, it opens the file as bytes.</p>

    <h2>Find</h2>
    <p>Find in this file works in text, code, tables and PDFs. Pure Peek marks the matches. The current match stands out. Previous match and Next match go through them. The count stops at 20,000. Above that, it shows 20,000+.</p>


    <h2>Web pages and SVG</h2>
    <p>Pure Peek shows HTML files and SVG drawings in the app. Scripts are off. Pure Peek loads nothing from outside the file. A page cannot call home. To copy the source, go to More.</p>

    <h2>Archives, audio, video and fonts</h2>
    <dl>
      <dt>Zip, tar, 7z and RAR</dt><dd>Pure Peek lists the folders inside a zip, tar, tar.gz, tgz, 7z or RAR file. It also lists a zip that has a password. Tap a file to open it. Pure Peek does not unpack the other files. You can open any file inside for free. This includes a locked file. A single .gz file, like a packed log, opens as the file inside. A tar file has no table of contents. A big tar.gz takes a moment to list. Before it opens, Pure Peek copies a big archive from shared storage into Pure Peek. This takes a moment.</dd>
      <dt>Audio and video</dt><dd>The controls are Play and pause, a seek bar, skip back, skip forward, speed and Repeat. Speed goes from 0.1x to 3x. Settings, Playback sets how far the skip keys go. Audio shows its cover art and tags. A sound file keeps playing with the screen off. Skip back, Pause, skip forward and Stop show in the notification. After you tap Stop there, the player keys in the app still work. Tap Play. The sound loads again at the place where you stopped. Close the file to end the sound. A sleep timer stops the sound after 15, 30, 45 or 60 minutes, or at the end of the file. A video can have Subtitles. Pure Peek looks for an SRT or VTT file next to the video, and it shows the video first. It also reads the subtitles that are inside the video. You can pick a subtitle file too. When a video has more than one sound track, you pick the one to play. Gestures on video: hold for 2x speed, double tap the sides to skip, and swipe up or down for brightness and volume. You can turn gestures off in Settings, Playback. With Pro, More on a video has Save this frame. It saves the whole frame as a PNG.
        <br><strong>Sound options (new in 1.50).</strong> Free: speed, Repeat, the sleep timer, subtitles and the choice of sound track. Pro: a ten band equalizer with ready curves, Louder, Even loudness, Mono, Balance, Pitch, Skip silence and a sound of its own for one file. Hold a key to hear the file plain. Pro also has bookmarks with notes, Repeat a part, Cut a part out and Save the sound of a video. A cut copies the sound or picture as it is. It does not encode it again. A video can only start at certain pictures, so the note tells you the real start. A MIDI file plays with the phone's own player. The sound options do not change it.</dd>
      <dt>Fonts</dt><dd>Pure Peek shows a sample at every size. A box lets you try your own words.</dd>
    </dl>

    <h2 id="books">Books and comics</h2>
    <p>EPUB and FB2 books open as a flowing page. One chapter shows at a time. To turn the page, swipe or tap either side. You can also scroll. Contents lists the chapters. Previous chapter and Next chapter move through them.</p>
    <p>Pure Peek keeps your text size, your Night pages setting and your place in each book. Links inside the book work. A link to the web asks you first. Books with DRM, MOBI or AZW3 do not open.</p>
    <p>CBZ, CBR and CB7 comics show their pictures as pages, in name order. Swipe them like photos. After the last page, a swipe opens the next file in the folder. You can read books and comics for free. Read aloud is a Pro feature.</p>

    <h2 id="pro">What Pro adds</h2>
    <p>You do not need Pro to open or view a file of any type. These tools are Pro features: signing, sorting a table, column stats and everything below. The phone does all the work. The files that you pick never change.</p>
    <ul>
      <li>Edit, merge and split PDFs: Turn, reorder and remove pages. Save pages as pictures.</li>
      <li>Black out parts of a PDF or photo. What is under the boxes is permanently removed.</li>
      <li>Sign PDFs and photos.</li>
      <li>Combine photos into one PDF.</li>
      <li>Compare two files line by line.</li>
      <li>Make privacy copies. Pure Peek removes the place, camera, author, dates and other details about you. You can do one file or many at once.</li>
      <li>Sort a table. See column totals and averages.</li>
      <li>Make a PDF smaller, to a size you pick. Shrink photos for email. You can aim for a file size, such as 200 KB, 500 KB, 1 MB or 2 MB, or type your own. Pure Peek tells you if it cannot reach the size.</li>
      <li>Edit photos: crop, rotate and flip, straighten, fix perspective, adjust, add text, draw and hide parts. Pure Peek saves a new copy without the place, camera or dates. The photo that you opened does not change.</li>
      <li>Collages: put two to nine photos in one picture. Pick the layout, spacing, shape and background.</li>
      <li>Save a frame of a video as a picture. Save the clip or the still of a motion photo.</li>
      <li>Lock a copy of a PDF with a password. Or make a copy without a password.</li>
      <li>Find and black out words, phone numbers, IBANs and email addresses.</li>
      <li>Convert and resize photos: Change HEIC, AVIF, WebP, PNG and JPG photos to JPG, PNG or WebP.</li>
      <li>Choose what a privacy copy of a photo or video keeps. For example, keep the date and remove the place.</li>
      <li>Add watermarks to PDFs and photos. Add page numbers to PDFs.</li>
      <li>Read text, Markdown, Word and PDF text aloud. This works with the screen off. Pick a natural voice, made on the phone.</li>
      <li>Sound options for audio and video: a ten band equalizer, Louder, Even loudness, Pitch, Skip silence, bookmarks, Repeat a part and Cut a part out.</li>
      <li>Read the text in photos and scans on the phone. No internet is needed.</li>
    </ul>
    <p>You pay one time. You keep Pro for good. There is no account. A control that needs Pro shows (Pro) after its name. Tap it to open the Pro sheet.</p>

    <h2>Settings</h2>
    <p>Settings is the last item in the bottom bar. It comes after Home and Recent. Each row is a name and one short line. Each row opens a small page. A page opens with a question, such as What do these do while I play? Tap it to read the answer. Back returns you to Settings at the place you left. Widget and About each open their own page.</p>
    <p>Privacy, Help and About are at the end. Language lists every language that Pure Peek has. Tap a language to use it in the app. Tap Follow the phone to use the language of the phone again.</p>
    <dl>
      <dt>Look</dt><dd>This row opens a drawer with four pictures: Follow the phone, Light, Dark and Black. Follow the phone uses Light by day. It uses Dark at night. Light is clear blue and white. Black is true black for OLED screens.</dd>
      <dt>Language</dt><dd>Follow the phone, or pick one of the languages of the app.</dd>
      <dt>Text</dt><dd>Set the text size, 8 to 20. Set what tidy JSON indents with, spaces or tabs, and how wide. Turn wrap long lines and line numbers on or off.</dd>
      <dt>Tables</dt><dd>Set whether the first row of a table holds the column names.</dd>
      <dt>Photos</dt><dd>Four switches: Keep zoom and place when stepping, Always show sharp pixels, Volume keys step through photos and A tap keeps the slideshow going. Each one is off until you turn it on.</dd>
      <dt>Books</dt><dd>Set the book text size. Set Turn pages in books and Night pages.</dd>
      <dt>Playback</dt><dd>Set how far Skip back and Skip forward go. Set Step back after a pause. Set Play again from the start for video and audio. Turn Gestures on video on or off.</dd>
      <dt>Read aloud</dt><dd>Set the speed of Read aloud (Pro). Pick a voice. This page also has the natural voices (Pro). See Read aloud with a natural voice below.</dd>
      <dt>Opening files</dt><dd>Check which app opens PDFs now. Make Pure Peek the app for PDFs. Show folders as a grid or a list. Sort folders newest first or by name. Remember recent files: If you turn this off, Pure Peek forgets the list at once.</dd>
      <dt>Signatures</dt><dd>Draw a new signature. See or delete the signatures that you keep. To sign with them, you need Pro.</dd>
      <dt>Widget</dt><dd>This row opens a page. The page shows the widgets and how to add them: Open files, Open a folder and Photos. Each one opens in one tap from the home screen.</dd>
      <dt>Privacy</dt><dd>This page shows the promises. It lists every permission that Pure Peek has and why. It shows what happens to your files. It also has the privacy policy. The permissions are Google Play billing for Pro. The foreground service and media playback let Read aloud (Pro) keep reading, and sound files keep playing, with the screen off. The page also has Block screenshots and the recents preview. When it is on, Pure Peek stays out of screenshots, screen recordings and the recent apps list.</dd>
      <dt>Pro</dt><dd>See what Pro adds. Buy it once. Or tap Restore purchase.</dd>
      <dt>How Pure Peek works</dt><dd>A page with pictures and a moving picture. It shows that your files stay on the phone and how to open a file.</dd>
      <dt>Help and feedback</dt><dd>This row has this guide, the report page and the privacy policy. It also has Share debug bundle. The bundle is one text file about the app and your phone: the version, your settings as on, off or a number, how the app last stopped and the last 300 events. It holds no file names and no text from your files. You send it yourself, from the share sheet.</dd>
      <dt>Support the developer</dt><dd>If Pure Peek helps you, you can support it. Insider is an optional subscription. The price is 0.99 a month through Google Play. Or buy Insider Lifetime: one payment of 19.99, with no subscription. It unlocks Insider and Pro for good. The money pays for bug fixes and new file formats. Insiders get new features first. We read their requests first. Insiders also get an Insider mark in About. After you subscribe, the row says thank you. It opens Google Play. You can cancel there at any time.</dd>
      <dt>More apps</dt><dd>This is one row. Its second line says Other apps by Zanoshky. It opens a page of its own with the list of the other apps.</dd>
      <dt>About</dt><dd>About is the last row. It opens a page with the version of Pure Peek that you have. An Insider also sees the Insider mark with its month. A Credits card lists the sources, with the makers of the natural voices. A plan that you bought shows its name and Unlocked. Thank you.</dd>
    </dl>

    <h2 id="voices">Read aloud with a natural voice (Pro)</h2>
    <p>A natural voice sounds more like a person than the voice of the phone. The phone makes it. Nothing that you read leaves the phone. It is a synthetic voice, not a real person. Google Play downloads the voice, so Pure Peek still has no internet permission. There are two packs. Heart reads English. It needs a phone with at least 4 GB of memory. The download is about 329 MB and it takes about 360 MB on the phone. The other pack has ten voices in 11 languages. The download is about 124 MB and it takes about 145 MB on the phone. A file in another language is read by a voice that speaks it. The voice of the phone still works too.</p>
    <p>Go to Settings, Read aloud, Natural voices. Tap a pack, then Download. Tap Stop to end a download. A pack that is ready lists its voices. Tap a voice to hear a sample. Remove takes the pack off the phone and frees the space. If a download fails, Pure Peek removes what it copied, so the space is free again. Two packs download one after the other. If a natural voice stops, the voice of the phone reads on from the same place.</p>

    <h2 id="updates">Updates</h2>
    <p>When Google Play has a new version, Pure Peek can fetch it while you keep reading. Then a bar above the bottom bar says a new version is ready. Tap Restart to use it. This takes a moment.</p>

    <h2>Languages</h2>
    <p>Pure Peek speaks English, German, Spanish, French, Portuguese, Russian, Turkish, Hindi, Indonesian, Japanese and Korean. Since 1.12, Pure Peek also speaks Italian, Dutch, Polish, Czech, Swedish, Romanian, Hungarian, Greek, Ukrainian, Vietnamese, Thai and Chinese. Pure Peek follows the language of the phone until you pick one. Go to Settings, then Language, to see every language. Tap Follow the phone to return to the language of the phone. Pure Peek shows Greek, Cyrillic and Vietnamese text in its own fonts.</p>

    <h2>Accessibility</h2>
    <p>Every control has a TalkBack label. Touch targets are at least 48 dp. Text grows with the text size of the phone, up to 200%. Text keeps a 7 to 1 contrast in every look.</p>
""")


page("cookbook.html", "Cookbook", "Short Pure Peek recipes. Open PDFs by default. Read a book or a comic. Look inside a RAR. Make privacy copies, sign files, black out text and more.", """
    <p class="kicker">Cookbook</p>
    <h1>Short recipes</h1>
    <p>Each recipe takes a few taps. A recipe marked Pro needs Pro. The other recipes are free.</p>

    <h2>Open every PDF in Pure Peek</h2>
    <ol><li>Tap a PDF in Files, Gmail or Downloads.</li><li>When Android asks, tap Pure Peek, then Always.</li><li>If another app opens the PDF, go to Settings, then Opening files. This screen names the app. Open its info page. Tap Clear defaults.</li></ol>

    <h2>Read a book</h2>
    <ol><li>Open an EPUB or FB2 file with Pure Peek.</li><li>Swipe or tap the sides to turn pages. Tap Contents to go to a chapter.</li><li>You can close the book at any time. It opens on the same page again.</li></ol>

    <h2>Read a comic</h2>
    <ol><li>Open Pure Peek. Tap Open a folder. Select the folder that contains your CBZ or CBR files.</li><li>Open the first file and swipe. After the last page, the next comic starts.</li></ol>

    <h2>Look inside a RAR or a 7z</h2>
    <ol><li>Open the archive with Pure Peek.</li><li>Browse the folders. Tap a file to view it.</li><li>If the archive has a lock, tap Type the password. A locked 7z also opens for free.</li></ol>

    <h2>Send a photo without the place (Pro)</h2>
    <ol><li>Open the photo. Tap More, then Share a privacy copy.</li><li>Select the app that sends the photo. Your photo does not change.</li></ol>

    <h2>Sign a PDF (Pro)</h2>
    <ol><li>Open the PDF. Tap the pen, or tap More, then Sign this PDF.</li><li>Select or draw a signature. Drag it into place. Then tap Sign.</li><li>Save, share or open the signed copy.</li></ol>

    <h2>Black out a phone number (Pro)</h2>
    <ol><li>Open the PDF or photo. Tap More, then Find and black out.</li><li>Select phone numbers. Or type the words to find.</li><li>Check the boxes. Save the copy. The app removes the text under the boxes.</li></ol>

    <h2>Get the text out of a scan (Pro)</h2>
    <ol><li>Open the photo or scanned PDF.</li><li>Tap More. Then tap Read the text in this photo, or Read the text in this page (for scans).</li><li>Copy the text. The phone reads it without internet.</li></ol>

    <h2>Copy text from a photo</h2>
    <ol><li>Open the photo. Long press a line of text in the photo.</li><li>Boxes show on the picture. Tap Select all to select every line.</li><li>Tap Copy, then tap Done. Or tap More, then tap Copy text in picture.</li></ol>
    <p>This is free. It works on the phone without internet.</p>

    <h2>See a Mermaid diagram in Markdown</h2>
    <ol><li>Open a Markdown file with a mermaid code block.</li><li>On the Formatted tab, Pure Peek draws the diagram as a picture. The Source tab shows the text.</li></ol>

    <h2>Listen to a document (Pro)</h2>
    <ol><li>Open a text, Markdown, Word file, book or PDF.</li><li>Tap More, then tap Read aloud. Read aloud keeps working with the screen off.</li></ol>

    <h2>Edit a photo (Pro)</h2>
    <ol><li>Open the photo. Tap More, then Edit photo. Or tap Edit a photo under Pro tools on the home screen.</li><li>Pick a tool: Crop, Rotate and flip, Straighten, Perspective, Adjust, Text, Draw or Hide.</li><li>Tap Save. Pure Peek makes a new copy without the place, camera or dates. The photo that you opened does not change.</li></ol>

    <h2>Hide a face or a number in a photo (Pro)</h2>
    <ol><li>Open the photo. Tap More, then Edit photo, then Hide.</li><li>Drag over what to hide. Choose Pixelate, Blur or Black out.</li><li>Use Black out for anything private. Pixelate and Blur can sometimes be reversed. Tap Save.</li></ol>

    <h2>Make a collage (Pro)</h2>
    <ol><li>On the home screen, tap Collage under Pro tools.</li><li>Pick two to nine photos.</li><li>Choose the Layout, Spacing, Shape and Background. Tap Save. The photos that you picked do not change.</li></ol>

    <h2>Shrink photos to a file size (Pro)</h2>
    <ol><li>Open a photo. Tap More, then Shrink for email. Or tap Shrink photos for email on the home screen.</li><li>Under Or aim for a file size, tap 200 KB, 500 KB, 1 MB or 2 MB. Or type a size and pick KB or MB.</li><li>Tap Shrink. If Pure Peek cannot get under the size, it says how small the photo can be.</li></ol>

    <h2>Play photos as a slideshow</h2>
    <ol><li>Open a folder, or pick two photos or more. Open one photo.</li><li>Tap More, then Slideshow.</li><li>Pick the seconds on each photo. Tap Start. A tap or Back stops it.</li></ol>

    <h2>Compare two photos at the same zoom</h2>
    <ol><li>Open Settings, then Photos. Turn on Keep zoom and place when stepping.</li><li>Open a photo from a folder. Zoom in. Step to the next photo. It opens at the same spot.</li></ol>

    <h2>Add subtitles to a video</h2>
    <ol><li>Open the video. Tap the Subtitles key.</li><li>Pick a subtitle file that Pure Peek found next to the video. Or tap Pick a subtitle file.</li><li>Pure Peek reads SRT and VTT files.</li></ol>

    <h2>Stop a sound after a while</h2>
    <ol><li>Open the sound file. Tap Sleep timer.</li><li>Pick 15, 30, 45 or 60 minutes. Or pick At the end of this file.</li></ol>

    <h2>Use a natural voice for Read aloud (Pro)</h2>
    <ol><li>Open Settings, then Read aloud. Find Natural voices.</li><li>Tap Heart (English) or the pack with ten voices. Tap Download. Google Play fetches it.</li><li>Tap a voice to hear it. Then open a text, Markdown, Word file, book or PDF and tap More, then Read aloud.</li></ol>

    <h2>Make a sound clearer (Pro)</h2>
    <ol><li>Open a sound file or a video. Tap the Sound key.</li><li>Pick a curve, such as Clear voice. Or turn on Louder, Even loudness or Skip silence.</li><li>Hold Hold to hear it plain to compare. Only for this file keeps the sound for this file alone.</li></ol>

    <h2>Repeat a part of a sound (Pro)</h2>
    <ol><li>Open the sound file. Tap Repeat a part at the start of the part.</li><li>Tap it again at the end. The part repeats until you tap Stop repeating this part.</li></ol>

    <h2>Send the debug bundle</h2>
    <ol><li>Open Settings, then Help and feedback.</li><li>Tap Share debug bundle. Send the text file in your report.</li></ol>

    <h2>Save a frame of a video (Pro)</h2>
    <ol><li>Pause the video where you want.</li><li>Tap More, then Save this frame. Pure Peek saves the whole frame as a PNG.</li></ol>

    <h2>Keep Pure Peek out of screenshots</h2>
    <ol><li>Open Settings, then Privacy.</li><li>Under Screen, turn on Block screenshots and the recents preview.</li></ol>

    <h2>Support Pure Peek monthly</h2>
    <ol><li>Go to Settings. Then tap Support the developer.</li><li>Tap Insider. Google Play shows the price and how to cancel.</li></ol>
    <p>You can pay once instead. Tap Insider Lifetime. It costs 19.99 one time. It is not a subscription. It unlocks Insider and Pro for good.</p>
    <p>This is optional. Insiders get new features first. We read their requests first. To manage or cancel the plan, tap the row again.</p>
""")
page("runbook.html", "Runbook", "Use this page when Pure Peek goes wrong. It covers Open with, files that open as bytes, big archives, books, Pro and the subscription.", """
    <p class="kicker">Runbook</p>
    <h1>When a problem occurs</h1>
    <p>This page shows what you see, why it happens and how to fix it. More answers are in the <a href="faq.html">questions</a>.</p>

    <h2>Pure Peek is not in Open with</h2>
    <p>Because another app always opens this kind of file, Android does not ask.</p>
    <ol><li>Open Settings, then Opening files in Pure Peek. The screen names the app.</li><li>Open the info page of that app. Tap Open by default, then Clear defaults.</li><li>Tap the file again. Pick Pure Peek, then Always.</li></ol>

    <h2>A file opens as bytes</h2>
    <p>Pure Peek does not know the format. The file can also be damaged. Pure Peek still shows the size and the checksum.</p>
    <ol><li>Check the end of the file name. A file with the wrong ending opens as its real type, with a note.</li><li>Report the problem. Name the kind of file. If the file holds nothing private, add a sample.</li></ol>

    <h2>A book will not open</h2>
    <p>Pure Peek cannot read books with DRM. It cannot read MOBI or AZW3 files. It cannot read an EPUB that has no list of contents.</p>
    <ol><li>Get a DRM free EPUB from the shop. You can also convert the book on a computer.</li></ol>

    <h2>A big archive is slow to open</h2>
    <p>Pure Peek must read a 7z, a RAR or a locked zip from a real file. First, Pure Peek copies an archive from shared storage inside Pure Peek.</p>
    <ol><li>Wait for the copy. The copy runs once each time you open the archive.</li></ol>

    <h2>A RAR or comic says it has a lock</h2>
    <p>Some RAR files hide even their file names behind a password. A locked comic does not ask for a password.</p>
    <ol><li>Unpack the file on a computer. Or ask the sender for a version without a password.</li></ol>

    <h2>A photo shows no place</h2>
    <p>Android hides the place from apps that do not have the media location permission. Pure Peek does not ask for this permission. About this file shows when this happened.</p>

    <h2>A camera raw file shows a small picture</h2>
    <p>Pure Peek shows the preview picture that the camera saved in the raw file. It does not draw the raw sensor data. The sheet says so. About this file shows the sensor size and the size of the picture in the file.</p>

    <h2>A picture says it is very large</h2>
    <p>Pure Peek shows a very large picture at reduced detail, so the phone stays smooth. The note says the size in megapixels. A copy of a photo over the limit also comes out smaller. The sheet tells you the size of the copy.</p>

    <h2>A video has no subtitles</h2>
    <p>Pure Peek reads SRT and VTT files. It looks for one next to the video.</p>
    <ol><li>Tap the Subtitles key. If it says that no subtitle file was found, tap Pick a subtitle file.</li><li>If it says that it could not read the subtitles, the file is another kind. Get an SRT or VTT file.</li></ol>

    <h2>A sound stops when I leave the app</h2>
    <p>A sound file keeps playing with the screen off. Pause and stop show in the notification. Close the file to stop it. A sleep timer stops it too.</p>
    <p>After you tap Stop in the notification, or after the sound waits paused in the background for 10 minutes, Pure Peek lets the sound go. The player in the app still works. Tap Play, and the sound loads again at the place where you stopped.</p>
    <ol><li>Check Sleep timer. If a timer is on, it says when the sound stops. Tap it, then Turn the timer off.</li></ol>

    <h2>A photo opens with a warning about the security update</h2>
    <p>This phone has no security update from September 2023 or later. A WebP picture from another app can attack the WebP reader of the phone.</p>
    <ol><li>Tap Open anyway only if you trust where the picture came from.</li></ol>

    <h2>The editor could not save the photo</h2>
    <p>Pure Peek could not write the copy. The file that you chose was not deleted, but it may be cut short.</p>
    <ol><li>Try saving again, or pick another place.</li><li>If you leave the editor, it asks Leave without saving? Your edits are lost. The photo that you opened does not change.</li></ol>

    <h2>The editor says the HDR layer is gone</h2>
    <p>A photo can have an HDR layer. Crop, rotate, flip and hide keep it. Straighten, perspective, adjust, text and draw remove it. Then the photo shows in normal range.</p>

    <h2>A collage leaves a photo out</h2>
    <p>A collage holds two to nine photos. If you pick more than nine, Pure Peek uses the first nine. If it cannot read a photo, it leaves that photo out and says so.</p>

    <h2>A natural voice will not download</h2>
    <p>Google Play downloads the voices. Pure Peek needs free space for the download and for the copy: about 690 MB for Heart and about 270 MB for the ten voices, plus a little spare room.</p>
    <ol><li>Free some space. Tap the pack in Settings, Read aloud, then Download.</li><li>Make sure that Pure Peek came from Google Play.</li><li>If a second pack waits, it starts when the first one is in place.</li></ol>

    <h2>Read aloud stops</h2>
    <p>Read aloud uses the voice engine of the phone. A PDF needs Android 15 or newer for its page text.</p>
    <ol><li>Open Android settings, then Text to speech. Make sure that you have a voice. Tap Play there.</li></ol>

    <h2>Pro is missing on a new phone</h2>
    <ol><li>Sign in to Google Play with the account that bought Pro.</li><li>Open Settings, then Pro, then See what Pro adds. Tap Restore purchase.</li><li>From version 1.35, Pure Peek shows the Google Play answer. You can see if Google Play found no Pro on this account, or if Pure Peek cannot reach Google Play.</li></ol>

    <h2>Pro says it needs the Google Play version</h2>
    <p>Pro is sold only in the copy of Pure Peek from Google Play. A copy from another source opens every file. That copy cannot sell Pro.</p>
    <ol><li>Install Pure Peek from Google Play. Then buy Pro, or tap Restore purchase there.</li></ol>

    <h2>A bar says a new version is ready</h2>
    <p>Google Play downloaded an update while you used the app.</p>
    <ol><li>Tap Restart. Pure Peek closes and opens again on the new version.</li></ol>

    <h2>The subscription will not start</h2>
    <p>Insider runs through Google Play. It cannot start if the phone has no account, if the Play Store is old, or if the copy is not from Google Play.</p>
    <ol><li>Open the Play Store once. Sign in if it asks.</li><li>Update Pure Peek and the Play Store, then try the row again.</li></ol>
    <p>To cancel, tap the same row. You can also open Play Store, then your profile, then Payments and subscriptions.</p>
""")
page("faq.html", "Questions", "Answers to common questions about Pure Peek, and what to try when something does not work.", f"""
    <p class="kicker">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>Pure Peek is not in the Open with list</h2>
    <p>Another app can always open that kind of file. Open Android settings. Open Apps and then select that app. Open the Open by default section, and tap Clear defaults. The next time you tap a file, Android asks again. In Settings, Opening files in Pure Peek shows the app that opens PDFs now.</p>

    <h2>Can I copy text from a photo?</h2>
    <p>Yes. It is free. Long press a line of text in the photo. Or choose Copy text in picture in More. It works on the phone. It does not need internet. The Pro tool reads all text in a photo or scan at one time.</p>

    <h2>Does a Mermaid diagram load anything from the internet?</h2>
    <p>No. The phone draws Mermaid diagrams in Markdown files. Nothing loads from outside. Mermaid is MIT licensed.</p>

    <h2>Can it edit files?</h2>
    <p>Pure Peek does not change the file that you open. Pro tools make a new copy. They include signing, privacy copies and the photo editor. The photo editor can crop, straighten, adjust, add text, draw and hide parts. It saves a new picture. A PDF editor turns, moves and removes pages.</p>

    <h2>Can it play my sound files in the background?</h2>
    <p>Yes. A sound file keeps playing with the screen off. Skip, pause and stop show in the notification. Close the file to stop it. You can also set a sleep timer. After a stop, Play in the app loads the sound again at the place where you stopped.</p>

    <h2>Can Pure Peek read aloud with a natural voice?</h2>
    <p>Yes, with Pro. Go to Settings, Read aloud. Two voice packs are there. Google Play downloads them. The phone makes the voice, and nothing that you read leaves it.</p>

    <h2>Can it open camera raw files, JPEG XL and QOI?</h2>
    <p>Yes. Pure Peek opens JPEG XL, QOI, animated PNG and camera raw files. A camera raw file shows the preview picture that the camera saved in it.</p>

    <h2>What is free and what is Pro?</h2>
    <p>You can open and view every file type for free. You do not need Pro for this. The tools need Pro. They include signing PDFs and photos, sorting a table and its column stats, black out, privacy copies, the photo editor, collages and more. See <a href="guide.html#pro">What Pro adds</a>.</p>

    <h2>What is Insider?</h2>
    <p>Insider is an optional subscription. It costs 0.99 USD or EUR a month. It is for users who want to help more. The money pays for bug fixes and new file formats. Insiders get new features before every other user. Each feature opens to every user on a set date. We read their bug reports and ideas first.</p>
    <p>Insiders also get an Insider mark in About. The mark shows their date. No free feature and no Pro feature moves behind Insider. Find Insider in Settings, under Support the developer. You can cancel at any time in Google Play.</p>
    <p>Insider Lifetime is a one time purchase of 19.99. It is not a subscription and it does not renew. It unlocks Insider and Pro for good.</p>

    <h2>Why does a photo show no place?</h2>
    <p>Android hides the place in a shared photo. It hides it from apps that do not ask for the media location permission. Pure Peek does not ask for it. The About this file screen shows when a photo has a place that Android hid. A privacy copy (Pro) also removes the place from the copy that you send.</p>

    <h2>How big a file can it open?</h2>
    <p>We tested a CSV of 500,000 rows (20 MB) and a 52 MB log. Both files open. You can scroll and search in both.</p>

    <h2>A file opens as bytes</h2>
    <p>Pure Peek shows as bytes any file that it cannot read. It shows the size and checksum. If you think the file must open, report it and name the kind of file. Attach a sample if the file holds nothing private.</p>

    <h2>Does it use the internet?</h2>
    <p>No. The app has no internet permission. Android stops it from going online. The web pages it shows load nothing from outside. See the <a href="privacy.html">privacy policy</a>.</p>
""")

page("report.html", "Report a bug", "Report a Pure Peek bug or ask for a feature on GitHub.", f"""
    <p class="kicker">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p>Tell us on GitHub if something is broken or if you have an idea. You need only a free GitHub account.</p>
    <div class="grid">
      <div class="card"><h2>Bug report</h2><p>A file opens wrong or looks wrong. The app can also crash.</p><a class="btn main" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card"><h2>Feature request</h2><p>Use this for a file type that Pure Peek should open. Use it also for a feature that you want Pure Peek to have.</p><a class="btn tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    <p id="insider" hidden><b>Insider:</b> We read your request first. The title starts with [insider]. This makes it stand out.</p>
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
      <li>Write one problem in each report. Then we can fix it faster.</li>
    </ul>

    <h2>What helps</h2>
    <dl>
      <dt>App version</dt><dd>Open Settings in Pure Peek, then About. The version is the last row.</dd>
      <dt>Phone model and Android version</dt><dd>Open Android settings, then About phone.</dd>
      <dt>The kind of file</dt><dd>Give the ending of its name, like .pdf or .csv. Give its size too.</dd>
      <dt>Steps</dt><dd>Give the steps that you took, one step on each line. Then we can repeat them.</dd>
      <dt>Expected and actual</dt><dd>Say what you expected to see. Say what happened.</dd>
      <dt>A picture or a sample</dt><dd>Add a screenshot or a short screen recording. You can also add the file, but only if it holds nothing private.</dd>
    </dl>
    <p>Issues on GitHub are public. Before you attach a screenshot or a file, make sure it shows nothing private.</p>

    <h2>Other ways</h2>
    <p>If you do not want to use GitHub, write to <span class="mail">support@zanoski.com</span> (<a href="mailto:support@zanoski.com">write an email</a>).</p>
""")



def body(n):
    return (Path(__file__).parent / "src" / f"{n}.body.html").read_text()


page("privacy.html", "Privacy policy", "How Pure Peek handles your data: it has no internet permission, so files you open stay on your phone.", body("privacy"))
page("terms.html", "Terms and conditions", "The terms for using the Pure Peek file viewer app for Android and Mac.", body("terms"))
page("changelog.html", "What's new", "Every version of Pure Peek for Android, newest first, with what each one added or fixed.", body("changelog"))
page("whitepaper.html", "How Pure Peek is built and tested", "Why Pure Peek is built with no internet and no storage permission, what it does better than the usual file viewer, and how it was tested.", body("whitepaper"))
page("mac.html", "Pure Peek for Mac", "Pure Peek for Mac: open any file and see it properly. One price of 2.49 euros, every tool included. No internet.", body("mac"))

import subprocess, sys
subprocess.run([sys.executable, str(Path(__file__).parent / "seo.py")], check=True)  # search head and sitemap
