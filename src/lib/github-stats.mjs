// Used both during the build and in the browser
export const repo = "wled/WLED";

async function get(path, headers) {
  try {
    const response = await fetch(`https://api.github.com/repos/${repo}${path}`, {
      headers,
      signal: AbortSignal.timeout(5000),
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return await response.json();
  } catch (error) {
    console.warn(`Could not get the GitHub stats for ${repo}${path}: ${error}`);
    return {};
  }
}

/** 950 -> "950", 19300 -> "19.3k" */
function formatCount(count) {
  if (count === undefined) return undefined;
  return count < 1000 ? `${count}` : `${(count / 1000).toFixed(1).replace(".0", "")}k`;
}

/** Latest stable release, stars and forks as text. Values are undefined if GitHub can't be reached. */
export async function fetchStats(headers = {}) {
  const [info, release] = await Promise.all([get("", headers), get("/releases/latest", headers)]);
  return {
    release: release.tag_name,
    stars: formatCount(info.stargazers_count),
    forks: formatCount(info.forks_count),
  };
}

let buildStats;
/** Like fetchStats, but only asks GitHub once per build instead of once per page. */
export function getBuildStats() {
  const token = process.env.GITHUB_TOKEN; // avoids the low anonymous rate limit in CI
  buildStats ??= fetchStats(token ? { Authorization: `Bearer ${token}` } : {});
  return buildStats;
}
