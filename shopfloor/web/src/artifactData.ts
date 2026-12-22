import { holds } from './useData.ts'
import type { Item } from './workPageData.ts'

/**
 * The data object of an artifact, as the pages' adapter contract states it (spec/adapters/pages.toml): an interface for
 * each of its schemas. tests/web/test_work_page_app.py fails when the two differ.
 */
export interface ArtifactData {
  shop: string
  name: string
  opens: string
  kind: string
  title: string
  status: string | null
  provenance: string | null
  fields: ArtifactField[]
  origins: Origin[]
  connections: Connection[]
  text: string
  mentions: Mention[]
}

export interface ArtifactField {
  name: string
  values: FieldValue[]
}

export interface FieldValue {
  said: string
  opens: string | null
}

export interface Origin {
  name: string
  kind: string
  title: string
  status: string | null
  opens: string | null
}

export interface Connection {
  connection: string
  name: string
  kind: string
  title: string
  status: string | null
  opens: string | null
  items: Item[]
  questions: string[]
}

export interface Mention {
  start: number
  end: number
  opens: string
  shown: string
}

export interface ArtifactRefused {
  refused: string
  name: string
}

export function isArtifactData(answer: unknown): answer is ArtifactData {
  return holds(
    answer,
    ['shop', 'name', 'opens', 'kind', 'title', 'text'],
    ['fields', 'origins', 'connections', 'mentions'],
  )
}

/** The address of the data of the artifact `name`. */
export const dataAddress = (name: string) => `/artifact.json?name=${encodeURIComponent(name)}`

/** The address of the page of the artifact `name`. */
export const pageAddress = (name: string) => `/${name.split('/').map(encodeURIComponent).join('/')}`
