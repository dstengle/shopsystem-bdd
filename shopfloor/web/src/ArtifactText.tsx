import Box from '@mui/material/Box'
import Stack from '@mui/material/Stack'
import Table from '@mui/material/Table'
import TableBody from '@mui/material/TableBody'
import TableCell from '@mui/material/TableCell'
import TableContainer from '@mui/material/TableContainer'
import TableHead from '@mui/material/TableHead'
import TableRow from '@mui/material/TableRow'
import Typography from '@mui/material/Typography'
import { useMemo } from 'react'
import type { ArtifactData } from './artifactData.ts'
import { blocksOf, type Block, type Inline } from './markdown.ts'
import { ThingLink } from './ThingLink.tsx'

function Words({ held }: { held: Inline[] }) {
  return held.map((piece, at) => {
    if (piece.is === 'words') return piece.text
    if (piece.is === 'mention') {
      return (
        <ThingLink key={at} opens={piece.mention.opens}>
          {piece.mention.shown}
        </ThingLink>
      )
    }
    return piece.is === 'code' ? (
      <Box key={at} component="code" sx={{ bgcolor: 'action.hover', borderRadius: 0.5, px: 0.5, fontSize: '0.92em' }}>
        <Words held={piece.held} />
      </Box>
    ) : (
      <strong key={at}>
        <Words held={piece.held} />
      </strong>
    )
  })
}

function Rows({ rows: [head, ...rows] }: { rows: Inline[][][] }) {
  return (
    <TableContainer>
      <Table size="small">
        <TableHead>
          <TableRow>
            {head.map((cell, at) => (
              <TableCell key={at}>
                <Words held={cell} />
              </TableCell>
            ))}
          </TableRow>
        </TableHead>
        <TableBody>
          {rows.map((row, at) => (
            <TableRow key={at}>
              {row.map((cell, n) => (
                <TableCell key={n} sx={{ verticalAlign: 'top' }}>
                  <Words held={cell} />
                </TableCell>
              ))}
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </TableContainer>
  )
}

const HEADINGS = ['h1', 'h2', 'h3', 'h4', 'h5', 'h6'] as const

function Shown({ block, under }: { block: Block; under: number }) {
  switch (block.is) {
    case 'paragraph':
      return (
        <Typography>
          <Words held={block.held} />
        </Typography>
      )
    case 'heading':
      return (
        <Typography
          component={HEADINGS[Math.min(Math.max(block.level, 2) + under, HEADINGS.length) - 1]}
          variant={block.level <= 2 ? 'h2' : 'h3'}
          sx={{ pt: 1 }}
        >
          <Words held={block.held} />
        </Typography>
      )
    case 'fence':
      return (
        <Box
          component="pre"
          sx={{ m: 0, p: 1.5, bgcolor: 'action.hover', borderRadius: 1, overflowX: 'auto', whiteSpace: 'pre-wrap', fontSize: 13 }}
        >
          <Words held={block.held} />
        </Box>
      )
    case 'table':
      return <Rows rows={block.rows} />
    case 'quoted':
      return (
        <Box component="blockquote" sx={{ m: 0, pl: 2, borderLeft: 4, borderColor: 'divider' }}>
          <Blocks blocks={block.blocks} under={under} />
        </Box>
      )
    case 'list':
      return (
        <Box component={block.ordered ? 'ol' : 'ul'} sx={{ m: 0, pl: 3 }}>
          {block.entries.map(({ value, blocks }, at) => (
            <li key={at} value={value}>
              <Blocks blocks={blocks} under={under} />
            </li>
          ))}
        </Box>
      )
  }
}

function Blocks({ blocks, under }: { blocks: Block[]; under: number }) {
  return (
    <Stack spacing={1.5}>
      {blocks.map((block, at) => (
        <Shown key={at} block={block} under={under} />
      ))}
    </Stack>
  )
}

/** An artifact's whole text below its header, each thing it names a link; its headings `under` levels further in. */
export function ArtifactText({ data, under = 0 }: { data: ArtifactData; under?: number }) {
  const blocks = useMemo(() => blocksOf(data), [data])
  return (
    <Box sx={{ overflowWrap: 'anywhere' }}>
      <Blocks blocks={blocks} under={under} />
    </Box>
  )
}
