import { test, expect } from '@playwright/test';

test('test', async ({ page }) =>{
    await page.goto('/');
    const pageHeadingTxt = 'Quest RPG';
    const pageHeading = page.getByRole('heading', { name: pageHeadingTxt });
    expect(await pageHeading.textContent()).toBe(pageHeadingTxt);
})