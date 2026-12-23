import { expect, test } from '@playwright/test';

test('snapshot', async ({ page }) => {
  await test.step('open', async () => {
    await page.goto('/web/20260101/site20.example.com/01940000000070008000000000000014');
    await expect(page.getByText('Pairrun page 20').first()).toBeVisible();
  });
});
