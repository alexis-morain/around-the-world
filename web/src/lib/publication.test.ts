import { describe, expect, it } from "vitest";
import { isPublished, slugOf } from "./publication";

const at = (s: string) => new Date(s);

describe("isPublished", () => {
  it("sort le jour même, dès minuit UTC", () => {
    expect(isPublished({ date: at("2027-01-05") }, at("2027-01-05T00:00:01Z"))).toBe(true);
  });
  it("garde un article futur invisible", () => {
    expect(isPublished({ date: at("2027-01-05") }, at("2027-01-04T23:59:59Z"))).toBe(false);
  });
  it("laisse un article passé en ligne", () => {
    expect(isPublished({ date: at("2027-01-05") }, at("2027-03-01T08:00:00Z"))).toBe(true);
  });
  it("ne sort jamais un brouillon, même en relecture", () => {
    expect(isPublished({ date: at("2020-01-01"), draft: true }, at("2027-01-05"), true)).toBe(false);
  });
  it("montre tout en relecture", () => {
    expect(isPublished({ date: at("2027-06-29") }, at("2027-01-01"), true)).toBe(true);
  });
});

describe("slugOf", () => {
  it("retire le dossier de langue et l'extension", () => {
    expect(slugOf("fr/series-turques")).toBe("series-turques");
    expect(slugOf("en/turkish-series.md")).toBe("turkish-series");
  });
});
