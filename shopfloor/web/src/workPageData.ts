/**
 * The data object of the work page, as the pages' adapter contract states it (spec/adapters/pages.toml): an interface
 * for each of its schemas. tests/web/test_work_page_data.py fails when the two differ, saying what is to stand here.
 */
export interface WorkPageData {
  shop: string
  prioritized: PrioritizedItem[]
  upcoming: StartedEpic[]
  building: BatchBeingBuilt[]
  completed: CompletedItem[]
  merged: MergedBatch[]
}

export interface PrioritizedItem {
  name: string
  title: string
  status: 'ready' | 'shaped'
  epics: Epic[]
}

export interface Epic {
  name: string
  title: string
}

export interface StartedEpic {
  epic: string
  title: string
  to_deliver: Item[]
}

export interface Item {
  name: string
  title: string | null
  status: string | null
}

export interface BatchBeingBuilt {
  name: string
  title: string
  status: string | null
  pull_request: string | null
  items: Item[]
}

export interface CompletedItem {
  name: string
  title: string
  batch: string
  merge_date: string | null
}

export interface MergedBatch {
  name: string
  title: string
  merge_date: string | null
}
