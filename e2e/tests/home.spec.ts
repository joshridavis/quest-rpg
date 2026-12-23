import { test, expect } from '@playwright/test';

test('home page shows correct heading text', async ({ page }) =>{
    await page.goto('/');
    const pageHeadingTxt = 'Quest RPG';
    const pageHeading = page.getByRole('heading', { name: pageHeadingTxt });
    expect(await pageHeading.textContent()).toBe(pageHeadingTxt);
})