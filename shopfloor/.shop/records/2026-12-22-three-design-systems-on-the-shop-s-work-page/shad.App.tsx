import { useState } from 'react'
import { Flag, GitBranch, Kanban, ListChecks, Moon, Target } from 'lucide-react'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Dialog, DialogContent, DialogFooter, DialogHeader, DialogTitle } from '@/components/ui/dialog'
import { Field, FieldGroup, FieldLabel } from '@/components/ui/field'
import { Input } from '@/components/ui/input'
import { Progress } from '@/components/ui/progress'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle } from '@/components/ui/sheet'
import { Sidebar, SidebarContent, SidebarGroup, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from '@/components/ui/sidebar'
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from '@/components/ui/table'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Textarea } from '@/components/ui/textarea'
import { building, completed, epics, items, matches, nav, percent, type Item } from './shop'
const icons = [Kanban, Target, ListChecks, Flag, GitBranch]
const variant = (s: string) => (s === 'ready' || s === 'building' || s === 'in-batch' ? 'default' : s === 'delivered' || s === 'done' || s === 'merged' ? 'secondary' : 'outline')
const Status = ({ s }: { s: string }) => <Badge variant={variant(s)}>{s}</Badge>
function Rows({ rows, open }: { rows: (Item & { batch?: string })[]; open: (i: Item) => void }) {
  return <Table><TableHeader><TableRow><TableHead>Item</TableHead><TableHead>Title</TableHead><TableHead>Value</TableHead><TableHead>Status</TableHead></TableRow></TableHeader>
    <TableBody>{rows.map((i) => <TableRow key={i.id}><TableCell><Button variant="link" className="h-auto p-0" onClick={() => open(i)}>{i.id}</Button></TableCell><TableCell className="whitespace-normal">{i.title}</TableCell><TableCell>{i.value.replace('-value', '')}</TableCell><TableCell><Status s={i.status} /></TableCell></TableRow>)}</TableBody></Table>
}
export default function App() {
  const [q, setQ] = useState(''); const [item, setItem] = useState<Item | null>(null); const [adding, setAdding] = useState(false)
  return <SidebarProvider><Sidebar><SidebarHeader className="p-4 text-lg font-semibold">shopsystem-bdd</SidebarHeader><SidebarContent><SidebarGroup><SidebarMenu>{nav.map((n, k) => { const I = icons[k]; return <SidebarMenuItem key={n}><SidebarMenuButton isActive={k === 0}><I />{n}</SidebarMenuButton></SidebarMenuItem> })}</SidebarMenu></SidebarGroup></SidebarContent></Sidebar>
    <SidebarInset className="min-w-0 overflow-x-hidden"><header className="sticky top-0 z-10 flex items-center gap-3 border-b bg-background px-6 py-3"><h1 className="flex-1 text-2xl font-semibold">Work</h1><Input aria-label="Filter items" placeholder="Filter items" className="w-60" value={q} onChange={(e) => setQ(e.target.value)} /><Button variant="outline" size="icon" aria-label="Dark mode" onClick={() => document.documentElement.classList.toggle('dark')}><Moon /></Button><Button onClick={() => setAdding(true)}>New item</Button></header>
      <div className="grid grid-cols-1 gap-6 p-6"><div className="grid grid-cols-[minmax(0,3fr)_minmax(0,2fr)] gap-6">
        <Card><CardHeader><CardTitle className="flex items-center gap-2"><h2>Being built: {building.id}</h2><Status s={building.status} /></CardTitle></CardHeader><CardContent><Rows rows={building.items} open={setItem} /></CardContent></Card>
        <Card><CardHeader><CardTitle><h2>Goals</h2></CardTitle></CardHeader><CardContent className="grid grid-cols-1 gap-3">{epics.slice(-5).map((e) => <div key={e.id} className="grid min-w-0 grid-cols-1 gap-1"><div className="flex min-w-0 justify-between gap-2 text-sm"><span className="min-w-0 truncate">{e.title}</span><span className="text-muted-foreground">{e.done}/{e.total}</span></div><Progress value={percent(e)} aria-label={e.title} /></div>)}</CardContent></Card></div>
        <Card><CardContent><Tabs defaultValue="next"><TabsList><TabsTrigger value="next">Prioritized ({items.length})</TabsTrigger><TabsTrigger value="done">Completed ({completed.length})</TabsTrigger></TabsList><TabsContent value="next"><Rows rows={items.filter((i) => matches(i, q))} open={setItem} /></TabsContent><TabsContent value="done"><Rows rows={completed.filter((i) => matches(i, q))} open={setItem} /></TabsContent></Tabs></CardContent></Card></div></SidebarInset>
    <Sheet open={!!item} onOpenChange={(o) => !o && setItem(null)}><SheetContent>{item && <><SheetHeader><SheetTitle>{item.id}</SheetTitle><SheetDescription className="text-foreground">{item.title}</SheetDescription></SheetHeader><div className="grid gap-4 px-4"><div className="flex gap-2"><Status s={item.status} /><Badge variant="outline">{item.value}</Badge><Badge variant="outline">{item.size}</Badge></div><p className="text-sm text-muted-foreground">{item.note}</p></div></>}</SheetContent></Sheet>
    <Dialog open={adding} onOpenChange={setAdding}><DialogContent><DialogHeader><DialogTitle>New item</DialogTitle></DialogHeader><FieldGroup><Field><FieldLabel htmlFor="t">Title</FieldLabel><Input id="t" required /></Field><Field><FieldLabel htmlFor="w">Why</FieldLabel><Textarea id="w" rows={3} /></Field><Field><FieldLabel htmlFor="g">Goal</FieldLabel><Select defaultValue={epics[0].id} items={epics.map((e) => ({ value: e.id, label: e.title }))}><SelectTrigger id="g"><SelectValue /></SelectTrigger><SelectContent>{epics.map((e) => <SelectItem key={e.id} value={e.id}>{e.title}</SelectItem>)}</SelectContent></Select></Field></FieldGroup><DialogFooter><Button variant="outline" onClick={() => setAdding(false)}>Cancel</Button><Button onClick={() => setAdding(false)}>Add item</Button></DialogFooter></DialogContent></Dialog>
  </SidebarProvider>
}
