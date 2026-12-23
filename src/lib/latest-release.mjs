/** Returns the tag of the latest stable WLED release, or undefined if GitHub can't be reached. */
async function fetchLatestRelease() {
  try {
    const token = process.env.GITHUB_TOKEN; // avoids the low anonymous rate limit in CI
    const response = await fetch("https://api.github.com/repos/wled/WLED/releases/latest", {
      headers: token ? { Authorization: `Bearer ${token}` } : {},
      signal: AbortSignal.timeout(5000),
    });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return (await response.json()).tag_name;
  } catch (error) {
    console.warn(`Could not get the latest WLED release, hiding the version badge: ${error}`);
  }
}

// Requested once per build, not once per page
export const latestRelease = await fetchLatestRelease();
