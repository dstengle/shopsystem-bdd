import { useState } from 'react'
import { ActionIcon, Anchor, AppShell, Badge, Button, Card, Drawer, Grid, Group, Modal, NavLink, Progress, Select, Stack, Table, Tabs, Text, TextInput, Textarea, Title, useMantineColorScheme } from '@mantine/core'
import { IconBinaryTree, IconChecklist, IconFlag, IconLayoutKanban, IconMoon, IconSearch, IconTarget } from '@tabler/icons-react'
import { building, completed, epics, items, matches, nav, percent, type Item } from './shop'
const icons = [IconLayoutKanban, IconTarget, IconChecklist, IconFlag, IconBinaryTree]
const colour = (s: string) => (s === 'delivered' || s === 'done' || s === 'merged' ? 'green' : s === 'ready' || s === 'building' || s === 'in-batch' ? 'shop' : 'gray')
const Status = ({ s }: { s: string }) => <Badge variant="light" color={colour(s)} tt="none" miw="max-content">{s}</Badge>
function Rows({ rows, open }: { rows: (Item & { batch?: string })[]; open: (i: Item) => void }) {
  return <Table highlightOnHover><Table.Thead><Table.Tr><Table.Th>Item</Table.Th><Table.Th>Title</Table.Th><Table.Th>Value</Table.Th><Table.Th>Status</Table.Th></Table.Tr></Table.Thead>
    <Table.Tbody>{rows.map((i) => <Table.Tr key={i.id}><Table.Td><Anchor component="button" size="sm" onClick={() => open(i)}>{i.id}</Anchor></Table.Td><Table.Td>{i.title}</Table.Td><Table.Td>{i.value.replace('-value', '')}</Table.Td><Table.Td><Status s={i.status} /></Table.Td></Table.Tr>)}</Table.Tbody></Table>
}
export default function App() {
  const [q, setQ] = useState(''); const [item, setItem] = useState<Item | null>(null); const [adding, setAdding] = useState(false)
  const { toggleColorScheme } = useMantineColorScheme()
  return <AppShell header={{ height: 64 }} navbar={{ width: 220, breakpoint: 'sm' }} padding="lg" layout="alt">
    <AppShell.Navbar p="md"><Title order={4} mb="md">shopsystem-bdd</Title>{nav.map((n, k) => { const I = icons[k]; return <NavLink key={n} component="button" label={n} active={k === 0} leftSection={<I size={18} />} style={{ borderRadius: 8 }} /> })}</AppShell.Navbar>
    <AppShell.Header px="lg"><Group h="100%"><Title order={1} size="h3" flex={1}>Work</Title><TextInput aria-label="Filter items" placeholder="Filter items" leftSection={<IconSearch size={16} />} value={q} onChange={(e) => setQ(e.currentTarget.value)} /><ActionIcon variant="default" size="lg" aria-label="Dark mode" onClick={toggleColorScheme}><IconMoon size={18} /></ActionIcon><Button onClick={() => setAdding(true)}>New item</Button></Group></AppShell.Header>
    <AppShell.Main><Stack gap="lg"><Grid>
      <Grid.Col span={7}><Card withBorder h="100%"><Group gap="xs" mb="sm"><Title order={2} size="h4">Being built: {building.id}</Title><Status s={building.status} /></Group><Rows rows={building.items} open={setItem} /></Card></Grid.Col>
      <Grid.Col span={5}><Card withBorder h="100%"><Title order={2} size="h4" mb="sm">Goals</Title><Stack gap="sm">{epics.slice(-5).map((e) => <div key={e.id}><Group justify="space-between" wrap="nowrap"><Text size="sm" truncate>{e.title}</Text><Text size="sm" c="dimmed">{e.done}/{e.total}</Text></Group><Progress value={percent(e)} aria-label={e.title} /></div>)}</Stack></Card></Grid.Col></Grid>
      <Card withBorder><Tabs defaultValue="next"><Tabs.List mb="sm"><Tabs.Tab value="next">Prioritized ({items.length})</Tabs.Tab><Tabs.Tab value="done">Completed ({completed.length})</Tabs.Tab></Tabs.List><Tabs.Panel value="next"><Rows rows={items.filter((i) => matches(i, q))} open={setItem} /></Tabs.Panel><Tabs.Panel value="done"><Rows rows={completed.filter((i) => matches(i, q))} open={setItem} /></Tabs.Panel></Tabs></Card></Stack></AppShell.Main>
    <Drawer opened={!!item} onClose={() => setItem(null)} position="right" title={item?.id} closeButtonProps={{ 'aria-label': 'Close' }}>{item && <Stack><Text>{item.title}</Text><Group gap="xs"><Status s={item.status} /><Badge variant="outline" color="gray" tt="none">{item.value}</Badge><Badge variant="outline" color="gray" tt="none">{item.size}</Badge></Group><Text size="sm" c="dimmed">{item.note}</Text></Stack>}</Drawer>
    <Modal opened={adding} onClose={() => setAdding(false)} title="New item" size="lg" closeButtonProps={{ 'aria-label': 'Close' }}><Stack><TextInput label="Title" required data-autofocus /><Textarea label="Why" rows={3} /><Select label="Goal" defaultValue={epics[0].id} data={epics.map((e) => ({ value: e.id, label: e.title }))} /><Group justify="flex-end"><Button variant="default" onClick={() => setAdding(false)}>Cancel</Button><Button onClick={() => setAdding(false)}>Add item</Button></Group></Stack></Modal>
  </AppShell>
}
