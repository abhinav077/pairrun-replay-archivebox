import { expect, test } from '@playwright/test';

test('home', async ({ page }) => {
  await test.step('open', async () => {
    await page.goto('/public/');
    await expect(page.getByText('Pairrun page 60').first()).toBeVisible();
  });
});
