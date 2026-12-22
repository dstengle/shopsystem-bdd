import raw from './data.json'
export type Item = { id: string; title: string; status: string; value: string; urgency: string; size: string; note: string }
export type Batch = { id: string; status: string; items: (Item & { task: string })[] }
export type Epic = { id: string; title: string; done: number; total: number }
export const { items, batches, epics } = raw as { items: Item[]; batches: Batch[]; epics: Epic[] }
export const building = batches[0]
export const completed = batches.slice(1).flatMap((b) => b.items.filter((i) => i.status === 'delivered').map((i) => ({ ...i, batch: b.id })))
export const matches = (i: Item, q: string) => (i.id + ' ' + i.title).toLowerCase().includes(q.toLowerCase())
export const nav = ['Work', 'Product', 'Requirements', 'Goals', 'Decisions']
export const percent = (e: Epic) => Math.round((100 * e.done) / Math.max(1, e.total))
