import { expect, test as setup } from '@playwright/test';

// The user app.seed makes, for a throwaway collection only.
setup('log in', async ({ page }) => {
  await page.goto('/admin/login/');
  await page.locator('input[name="username"]').fill('admin');
  await page.locator('input[name="password"]').fill('pairrun-test-only');
  await page.locator('input[type="submit"], button[type="submit"]').first().click();
  await expect(page).not.toHaveURL(/login/);
});
