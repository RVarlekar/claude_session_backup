# ./moneycontrol project ke liye railway me password स्टोर करन

session `d8e0e1ec-bd06-4aa3-bc30-d72c755b0e4b` | 2026-12-08T04:29 -> 2026-12-08T04:31 (UTC) | 3 messages

### USER 2026-12-08T04:29
./moneycontrol project ke liye railway me password स्टोर करने के लिए कौन सा मैकेनिज्म यूज़ किया है, क्योंकि मैं मेरा पासवर्ड भूल गया हूँ, तो मेरे पास पासवर्ड का हैश है, तो मैं वो हैश ट्राई कर पाऊँ।

### CLAUDE 2026-12-08T04:30
मैं पहले moneycontrol project में password storage का mechanism देखता हूँ।

### CLAUDE 2026-12-08T04:31
मैंने mechanism देख लिया। यहाँ एक ज़रूरी बात समझनी होगी जो आपके plan को बदल देगी।

## Password कैसे store होता है

[backend/accounts/passwords.py](MoneyControl/backend/accounts/passwords.py) के हिसाब से:

- **Primary: `argon2id`** (`argon2-cffi` package) — अगर installed है। Stored format: `$argon2id$v=19$m=...,t=...,p=...$salt$hash`
- **Fallback: `scrypt`** (Python standard library, RFC 7914) — argon2 न हो तो। Format: `$scrypt$n=16384,r=8,p=1$salt$hash`

दोनों **salted** और **one-way (memory-hard)** हैं।

## आपका plan क्यों काम नहीं करेगा ⚠️

> "मेरे पास हैश है, तो मैं वो हैश ट्राई कर पाऊँ"

ये काम नहीं करेगा, क्योंकि:

1. **Login में हैश नहीं डाला जाता** — [verify_password()](MoneyControl/backend/accounts/passwords.py#L58) आपका *plain-text password* लेता है, उसको stored salt के साथ दोबारा hash करता है, फिर दोनों hashes compare करता है। Login form में हैश paste करेंगे तो वो उस हैश का हैश बनाकर compare करेगा → fail.
2. **हैश से password वापस नहीं निकलता** — argon2id/scrypt one-way हैं। Salt random है, इसलिए reverse करना practically impossible है।

यानी हैश होने से password recovery का कोई रास्ता नहीं खुलता।

## सही तरीका: password **reset** करना

चूँकि ये आपका ही project और Railway DB है, आप नया password सेट कर सकते हैं। [backend/accounts/cli.py](MoneyControl/backend/accounts/cli.py#L8) में command है:

```bash
# MoneyControl folder से, Railway DB को point करके:
python -m backend.accounts.cli reset-password --email you@example.com
```

ये hidden prompt पर दो बार नया password माँगेगा, DB में नया hash लिख देगा, और आपके सभी browsers sign-out हो जाएँगे। उसके बाद नया password से login।

**Railway DB पर चलाने के लिए** दो विकल्प हैं — बताइए कौन सा करूँ:

1. **`--database-url`** से सीधे Railway का Postgres connection string देकर (मैं `railway` MCP से उस project का `DATABASE_URL` variable निकाल सकता हूँ)।
2. Railway के अंदर ही command चलाना।

या फिर email-based reset flow भी है ([recovery.py](MoneyControl/backend/accounts/recovery.py) + `outbox` command) — अगर वो आपको पसंद हो।

क्या मैं Railway से इस project का `DATABASE_URL` निकालकर reset-password चलाने में मदद करूँ?
