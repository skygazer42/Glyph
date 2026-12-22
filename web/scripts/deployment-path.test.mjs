import assert from 'node:assert/strict'
import { readFile } from 'node:fs/promises'
import { test } from 'node:test'

const source = await readFile(new URL('../src/utils/deploymentPath.js', import.meta.url), 'utf8')

async function loadWithBase(base) {
  const injected = source.replace('import.meta.env?.BASE_URL', JSON.stringify(base))
  return import(`data:text/javascript;base64,${Buffer.from(injected).toString('base64')}`)
}

test('root deployment preserves API and upload paths', async () => {
  const { deploymentPath } = await loadWithBase('/')
  assert.equal(deploymentPath('/api/auth/me'), '/api/auth/me')
  assert.equal(deploymentPath('/api/uploads/staff'), '/api/uploads/staff')
})

test('subpath deployment keeps auth, uploads, streams and original files under the app', async () => {
  const { deploymentPath } = await loadWithBase('/glyph/')
  for (const path of ['/api/auth/me', '/api/uploads/staff', '/api/agent/agui', '/resources/policy.pdf']) {
    assert.equal(deploymentPath(path), `/glyph${path}`)
  }
})
