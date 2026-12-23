import { expect, test } from '@playwright/test';

test('snapshots', async ({ page }) => {
  await test.step('open', async () => {
    await page.goto('/admin/core/snapshot/');
    await expect(page.getByText('Pairrun page 60').first()).toBeVisible();
  });
});
