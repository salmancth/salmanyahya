# salmanyahya.com

Personal website in Swedish and English. Static pages, one stylesheet, one script and a small PHP contact form. No framework.

- `build.py`: all text and page templates. Run `python build.py` to write the pages to `site/`.
- `courses.py`: the text of the courses in the learning portal.
- `site/`: the website. Only the contents of this folder belong on the server.
- `site/css/site.css`, `site/js/site.js`: look and animation, edited by hand.
- `edu/`: the education portal on `edu.salmanyahya.com` and its seven course addresses. It has its own guide in `edu/README.md`.
- `preview.php`: local preview, `php -S 127.0.0.1:4187 preview.php`. Never upload it.
- `BRAND.md`: colours, type, motion and tone.

## Contact form

The mail password is not in this repository. `site/config/secrets.php` reads it from `salmanyahya-secrets.php`, one level above the web root. See `site/config/secrets.example.php`.

Spam protection is Cloudflare Turnstile. The public site key is in `build.py`; the secret key is `TURNSTILE_SECRET` in the same server file. `site/api/contact.php` sends no mail unless Cloudflare confirms the token.

## Publishing

Copy the changed files over SSH, one by one. Do not mirror or delete: the server also holds folders that are not in this repository.
