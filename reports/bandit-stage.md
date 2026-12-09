# Этап 6. Bandit

## До исправлений

Команда: `..\.venv\Scripts\python.exe -m bandit -r src`

Код возврата: **1**

```text
PS D:\study\hm6_OKIT\Task 6> ..\.venv\Scripts\python.exe -m bandit -r src
[main]  INFO    profile include tests: None
[main]  INFO    profile exclude tests: None
[main]  INFO    cli include tests: None
[main]  INFO    cli exclude tests: None
[main]  INFO    running on Python 3.14.2
Run started:2026-12-09 09:18:31.570839+00:00

Test results:
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
   Location: src\ru\hse\Account.py:15:12
14
15              r = random.Random(hash(login))
16              for i in range(len(self._private_key)):

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b403-import-pickle
   Location: src\ru\hse\OperationResponse.py:2:0
1       import base64
2       import pickle
3       from typing import Any

--------------------------------------------------
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b107_hardcoded_password_default.html
   Location: src\ru\hse\client\AccountManager.py:24:4
23          @staticmethod
24          def get_encoded_password(password: str = "") -> Optional[str]:
25              return f"encoded_{password}" if password else None
26

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:136:8
135         def call_register(self, login: str, password: str) -> OperationResponse:
136             assert self.server_auth_data is not None
137             response = self.server_auth_data.register(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:162:8
161         def call_login(self, login: str, password: str) -> OperationResponse:
162             assert self.server_auth_data is not None
163             response = self.server_auth_data.login(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:189:8
188         def call_logout(self, account: Account) -> OperationResponse:
189             assert self.server_auth_data is not None
190             session = account.get_active_session()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:17:23
16              try:
17                  response = requests.post(
18                      f"{self.connection_uri}/account/withdraw",
19                      json=json_body,
20                      headers=headers,
21                  )
22                  response.raise_for_status()

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b501_request_with_no_cert_validation.html
   Location: src\ru\hse\client\ApiClient.py:37:23
36                      headers=headers,
37                      verify=False,
38                  )
39                  response.raise_for_status()
40                  return OperationResponse.from_string(response.text)
41              except requests.ConnectionError as ce:
42                  return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
43              except Exception as e:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:33:23
32              try:
33                  response = requests.post(
34                      f"{self.connection_uri}/account/deposit",
35                      json=json_body,
36                      headers=headers,
37                      verify=False,
38                  )
39                  response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:50:23
49              try:
50                  response = requests.post(
51                      f"{self.connection_uri}/account/balance",
52                      json=json_body,
53                      headers=headers,
54                  )
55                  response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:66:23
65              try:
66                  response = requests.post(
67                      f"{self.connection_uri}/register", json=data, headers=headers
68                  )
69                  response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:81:23
80              try:
81                  response = requests.post(
82                      f"{self.connection_uri}/login", json=data, headers=headers
83                  )
84

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:96:23
95              try:
96                  response = requests.post(
97                      f"{self.connection_uri}/account/logout", json=json_body, headers=headers
98                  )
99

--------------------------------------------------

Code scanned:
        Total lines of code: 641
        Total lines skipped (#nosec): 0

Run metrics:
        Total issues (by severity):
                Undefined: 0
                Low: 6
                Medium: 6
                High: 1
        Total issues (by confidence):
                Undefined: 0
                Low: 6
                Medium: 1
                High: 6
Files skipped (0):
PS D:\study\hm6_OKIT\Task 6> $LASTEXITCODE
1
```

## Что изменено

В `Account` удалены `_private_key` и его генерация. Поле не использовалось, а ключ создавался через `random.Random(hash(login))`, который не подходит для секретных данных.

В `AccountManager` пустое значение по умолчанию для пароля заменено на `None`. Три `assert` заменены явными проверками `server_auth_data`, после которых выбрасывается `RuntimeError`, если источник авторизации не инициализирован.

В `ApiClient` для всех шести запросов установлен таймаут 10 секунд. Параметр `verify=False` удалён, поэтому проверка сертификата TLS больше не отключается.

Импорт `pickle` оставлен для сериализации исходящих данных через `pickle.dumps`. В коде нет вызова `pickle.loads`, поэтому предупреждение B403 относится к импорту, а не к загрузке недоверенных объектов. На импорте отмечено только это правило: `# nosec B403`.

## После исправлений

Команда: `..\.venv\Scripts\python.exe -m bandit -r src`

Код возврата: **0**

```text
[main]  INFO    profile include tests: None
[main]  INFO    profile exclude tests: None
[main]  INFO    cli include tests: None
[main]  INFO    cli exclude tests: None
[main]  INFO    running on Python 3.14.2
Run started: 2026-12-09 09:41:27.836535+00:00

Test results:
        No issues identified.

Code scanned:
        Total lines of code: 651
        Total lines skipped (#nosec): 0

Run metrics:
        Total issues (by severity):
                Undefined: 0
                Low: 0
                Medium: 0
                High: 0
        Total issues (by confidence):
                Undefined: 0
                Low: 0
                Medium: 0
                High: 0
Files skipped (0):
```

