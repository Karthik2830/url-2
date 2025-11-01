# 🧪 Test URLs for URL Threat Detection System

## ✅ Safe/Benign URLs (Should Show: SAFE - Low Threat Probability)

### Reputable Websites:
```
https://www.google.com
https://github.com
https://stackoverflow.com
https://www.microsoft.com
https://www.python.org
https://www.wikipedia.org
https://www.reddit.com
https://www.amazon.com
https://www.amazon.in
https://www.facebook.com
https://www.linkedin.com
https://www.twitter.com
```

### Common Legitimate Services:
```
https://mail.google.com
https://drive.google.com
https://docs.google.com
https://www.youtube.com
https://www.netflix.com
https://www.spotify.com
https://www.paypal.com
https://www.bankofamerica.com
https://www.chase.com
```

### Educational & Government:
```
https://www.harvard.edu
https://www.mit.edu
https://www.nasa.gov
https://www.whitehouse.gov
https://www.irs.gov
```

**Expected Result:** ✅ SAFE (Threat Probability: 0-30%)

---

## ⚠️ Suspicious/Malicious URLs (Should Show: MALICIOUS - High Threat Probability)

### IP Address URLs:
```
http://192.168.1.1/admin
http://192.168.0.1/login
http://10.0.0.1/paypal
http://172.16.0.1/verify
http://127.0.0.1/phishing
```

### Shortened URLs (Bitly, TinyURL, etc.):
```
https://bit.ly/suspicious-link
https://tinyurl.com/malicious
https://t.co/dangerous
https://goo.gl/suspicious
https://ow.ly/phishing
http://short.link/malware
```

### URLs with Suspicious Keywords:
```
https://verify-paypal.com/login
https://update-account-bank.com
https://secure-login-paypal.com
https://paypal-verify-urgent.com
https://account-suspended-verify.com
https://update-your-info.com
https://verify-account-secure.com
```

### Suspicious Domain Patterns:
```
http://paypal-secure-verify.com
https://paypal-account-verify.net
http://bank-login-update.org
https://amazon-update-account.com
https://microsoft-verify-account.com
http://suspended-account-login.com
```

### URLs with Many Special Characters:
```
https://example.com/very-long-path-name-with-many-dashes-and-numbers-12345-67890.php?id=123&token=abc&verify=true&update=now
http://suspicious.com/path?param1=value1&param2=value2&param3=value3&param4=value4
```

### URLs with Suspicious Patterns:
```
https://www.paypal.com.paypal-login.com
http://facebook.com.facebook-verify.com
https://google.com.google-update.com
http://amazon.com.amazon-secure.com
```

### URLs with Suspicious Subdomains:
```
https://verify.paypal.com.suspicious.com
http://secure.bank.com.phishing.com
https://update.account.com.malicious.net
```

**Expected Result:** ⚠️ MALICIOUS (Threat Probability: 70-100%)

---

## 🎯 Edge Cases / Interesting Examples

### Mixed Signals:
```
https://bit.ly/legitimate-link  (Shortened but safe)
http://192.168.1.1  (IP but might be router - depends on context)
https://paypal.com/paypal  (Repeated domain name - suspicious)
```

### Long URLs:
```
https://www.example.com/very/very/long/path/name/that/goes/on/and/on/with/many/slashes/and/might/be/suspicious/because/of/length
```

### URLs with Special Characters:
```
https://example.com/path?email=test@test.com&redirect=http://malicious.com
http://example.com#javascript:alert('xss')
```

### Subdomain Heavy:
```
https://very.deep.nested.subdomain.example.com/path
```

---

## 📊 Test Scenarios

### Scenario 1: Verify Safe Detection
**Test these and expect SAFE:**
```
https://www.google.com
https://github.com/microsoft
https://stackoverflow.com/questions
https://www.python.org/downloads
```

**Expected:** Threat Probability < 30%

---

### Scenario 2: Verify Malicious Detection
**Test these and expect MALICIOUS:**
```
http://192.168.1.1/admin
https://bit.ly/suspicious-link-123
https://verify-paypal-account.com/login
http://paypal-secure-verify.net
```

**Expected:** Threat Probability > 70%

---

### Scenario 3: Test Feature Detection

**IP Address Detection:**
```
http://192.168.1.1
http://10.0.0.1/admin
```

**Shortened URL Detection:**
```
https://bit.ly/abc123
https://t.co/xyz789
```

**Suspicious Keywords:**
```
https://verify-account-paypal.com
https://update-bank-secure.com
```

**Many Query Parameters:**
```
https://example.com?param1=1&param2=2&param3=3&param4=4&param5=5
```

---

## 🎯 Recommended Test Sequence

### 1. Start with Clear Safe Examples:
```
https://www.google.com
https://github.com
https://stackoverflow.com
```

### 2. Test Clear Malicious Examples:
```
http://192.168.1.1/admin
https://bit.ly/suspicious
https://verify-paypal-account.com
```

### 3. Test Edge Cases:
```
https://bit.ly/legitimate  (Shortened but might be safe)
http://paypal.com.paypal-login.com  (Suspicious pattern)
```

### 4. Test Your Own URLs:
Enter URLs you encounter in real life to see how the system classifies them.

---

## 📈 What to Look For in Results

### For Safe URLs:
- ✅ Threat Probability: **0-30%**
- ✅ Prediction: **SAFE**
- ✅ Confidence: **High** (if well-known domain)

### For Malicious URLs:
- ⚠️ Threat Probability: **70-100%**
- ⚠️ Prediction: **MALICIOUS**
- ⚠️ Confidence: **High** (if strong indicators)

### Feature Analysis:
Check the "Feature Details" section to see:
- `has_ip`: 1 for IP addresses
- `is_shortened_url`: 1 for shortened URLs
- `has_suspicious_keywords`: 1 if keywords detected
- `url_length`: Longer URLs might be suspicious
- `entropy`: High entropy can indicate randomness/maliciousness

---

## 🚨 Important Notes

### ⚠️ Warning:
- **Don't actually visit suspicious URLs** - just test them in the app
- Some malicious URLs are examples only
- Real malicious URLs could harm your computer

### 📝 Real-World Testing:
1. Use URLs from phishing emails (safely)
2. Test shortened links before clicking
3. Verify URLs from suspicious sources
4. Check URLs from unexpected emails

### 🔍 Understanding Results:
- **0-30% threat**: Likely safe
- **30-50% threat**: Caution advised
- **50-70% threat**: Suspicious
- **70-100% threat**: Very likely malicious

---

## 💡 Best Practices for Testing

1. **Start with known safe URLs** to verify the system works
2. **Test suspicious patterns** to see detection capability
3. **Compare different models** using the sidebar selector
4. **Check SHAP explanations** to see which features matter
5. **Review feature details** to understand why URLs are flagged

---

## 🎯 Quick Test List (Copy & Paste)

**Safe:**
```
https://www.google.com
https://github.com
https://stackoverflow.com
https://www.python.org
```

**Malicious:**
```
http://192.168.1.1/admin
https://bit.ly/suspicious
https://verify-paypal-account.com/login
http://paypal-secure-verify.net
```

---

**Happy Testing!** 🧪

Remember: The system analyzes URL characteristics, not actual content, so results are based on patterns and features, not real-time threat intelligence.

