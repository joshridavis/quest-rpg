import { test, expect } from '@playwright/test';

test('GET /health returns 200 and ok status', async ({ request })=>{
    const response = await request.get('/health');

    expect(response.status()).toBe(200);

    const body = await response.json();
    expect(body).toEqual({ status: 'ok'});
});