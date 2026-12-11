import { defineDurable } from "@zapier/zapier-durable";
import { createZapierSdk } from "@zapier/zapier-sdk";
import { z } from "zod";

const sdk = createZapierSdk();

// Library lives in GitHub: replace calendar.json + images to refresh content, no code change needed.
const CALENDAR_URL = "https://raw.githubusercontent.com/remcoonline/tiktok-media/main/gbp-remco/calendar.json";
const GBP_APP_KEY = "GoogleMyBusinessCLIAPI";
const GBP_CONNECTION = "gbp_remco";
const GBP_LOCATION = "locations/4789683441105601161"; // Remco Online llc Real estate & Mortgage Counseling Center

const InputSchema = z
  .object({
    // Optional: force a specific library day (1-N) for manual/test runs.
    day: z.number().int().min(1).nullable().optional(),
  })
  .loose();

const PostSchema = z.object({ day: z.number(), image: z.string(), summary: z.string() });
const CalendarSchema = z
  .object({ start_date: z.string(), posts: z.array(PostSchema).min(1) })
  .loose();

function nyDate(iso: string): string {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: "America/New_York",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).format(new Date(iso));
}

// Pure day count for a YYYY-MM-DD string (no Date API, safe outside steps).
function dayNumber(ymd: string): number {
  let [y, m, d] = ymd.split("-").map(Number);
  y -= m <= 2 ? 1 : 0;
  const era = Math.floor(y / 400);
  const yoe = y - era * 400;
  const doy = Math.floor((153 * (m + (m > 2 ? -3 : 9)) + 2) / 5) + d - 1;
  const doe = yoe * 365 + Math.floor(yoe / 4) - Math.floor(yoe / 100) + doy;
  return era * 146097 + doe;
}

export default defineDurable({
  name: "remco-daily-gbp-post",
  inputSchema: InputSchema,
  run: async (ctx, rawInput) => {
    const input = InputSchema.parse(rawInput ?? {});

    const today = await ctx.step("capture-ny-date", async () => nyDate(new Date().toISOString()));

    const calendarPage = await ctx.step("fetch-post-calendar", async () =>
      sdk.runAction({
        appKey: "WebHookCLIAPI",
        actionType: "write",
        actionKey: "get",
        inputs: { url: CALENDAR_URL, data: { v: today }, unflatten: "no" },
      }),
    );

    const calendar = CalendarSchema.parse(calendarPage.data[0]);
    const posts = calendar.posts;
    const offset = dayNumber(today) - dayNumber(calendar.start_date);
    const index = input.day
      ? (input.day - 1) % posts.length
      : ((offset % posts.length) + posts.length) % posts.length;
    const post = posts[index];

    const created = await ctx.step("create-gbp-post", async () =>
      sdk.runAction({
        appKey: GBP_APP_KEY,
        actionType: "write",
        actionKey: "create_post",
        connection: GBP_CONNECTION,
        inputs: {
          location: GBP_LOCATION,
          topic_type: "STANDARD",
          post_summary: post.summary,
          photo_source_url: post.image,
          call_to_action_type: "CALL",
        },
      }),
    );

    return { date: today, day: post.day, image: post.image, result: created.data[0] ?? null };
  },
});
