export function deploymentPath(path) {
  const base = (import.meta.env?.BASE_URL || '/').replace(/\/$/, '')
  return `${base}${path}`
}
