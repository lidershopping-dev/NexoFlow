import { expect, test } from "@playwright/test";

for (const theme of ["claro","grafite"]) {
  for (const width of [375, 1440]) {
    test(`Academy no Hub e ajuda do Métricas sem Hub em ${width}px, ${theme}`, async ({page}) => {
      await page.setViewportSize({width,height:900});
      await page.addInitScript(value => localStorage.setItem("nexoflow.central.tema",value),theme);
      await page.goto("/?academy=1#documentacao");
      await expect(page.locator("html")).toHaveAttribute("data-tema",theme);
      const academy = page.getByRole("region",{name:"Academy do NexoFlow"});
      const lessons = academy.locator(".ac-list button");
      await expect(lessons).toHaveCount(11);
      await expect(academy.locator("video")).toHaveAttribute("src",/01\.mp4$/);
      await academy.getByRole("searchbox").fill("primeira resposta");
      await lessons.first().click();
      await expect(academy.locator("video")).toHaveAttribute("src",/09\.mp4$/);
      await expect(academy.locator("track")).toHaveAttribute("src",/09\.vtt$/);
      await expect.poll(()=>page.evaluate(()=>document.body.scrollWidth)).toBeLessThanOrEqual(width);
      await academy.getByText("Consultar Manual do NexoFlow").click();
      await expect(page.getByRole("heading",{name:"Manual do NexoFlow",exact:true})).toBeVisible();

      const calls = [];
      await page.route("**/api/central/v1/**", route => {
        const path = new URL(route.request().url()).pathname;
        if (path.endsWith("/sessao")) return route.fulfill({json:{
          ambientes:["homologacao"], papel:"convidado_metricas", hub_disponivel:false, metricas_farma:true,
        }});
        if (!path.endsWith("/metricas/vendas")) calls.push(path);
        return route.fulfill({status:503});
      });
      await page.goto("/#metricas");
      await page.reload();
      await page.getByRole("button",{name:"Ajuda do Métricas"}).click();
      const dialog = page.getByRole("dialog",{name:"Central de aprendizagem"});
      await dialog.getByRole("button",{name:/Academy/}).click();
      await expect(dialog.locator("video")).toHaveAttribute("src",/02\.mp4$/);
      await dialog.getByText("Consultar Manual do NexoFlow").click();
      await expect(dialog.locator("details[open] summary").first()).toHaveText("Vendas");
      await expect.poll(()=>dialog.evaluate(el=>el.scrollWidth-el.clientWidth)).toBeLessThanOrEqual(1);
      await page.keyboard.press("Escape");
      await expect(dialog).toBeHidden();
      await expect(page).toHaveURL(/#metricas$/);
      expect(calls).toEqual([]);
    });
  }
}
