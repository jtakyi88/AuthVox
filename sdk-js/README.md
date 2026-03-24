# AuthVox JavaScript SDK

```ts
import { AuthVoxClient } from '@authvox/sdk';

const client = new AuthVoxClient({
  baseUrl: 'http://localhost:8000',
  apiKey: 'avx_xxx',
});

const auth = await client.startVoiceAuth('user@example.com');
```

Covers enrollment, prompted voice auth, quick auth, PIN verification, and conversational workflow APIs.
