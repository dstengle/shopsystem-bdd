import CloseIcon from '@mui/icons-material/Close'
import Box from '@mui/material/Box'
import Button from '@mui/material/Button'
import Drawer from '@mui/material/Drawer'
import IconButton from '@mui/material/IconButton'
import Skeleton from '@mui/material/Skeleton'
import Stack from '@mui/material/Stack'
import { useEffect, useRef } from 'react'
import { ArtifactParts } from './ArtifactParts.tsx'
import { dataAddress, isArtifactData, pageAddress } from './artifactData.ts'
import { NotRead } from './NotRead.tsx'
import { useData } from './useData.ts'

interface BesidePanelProps {
  /** the artifact name of the thing it shows */
  name: string
  /** whether there is room for it beside the page; else it comes from the bottom, over the page */
  wide: boolean
  width: number
  close: () => void
}

/** A connected thing in a panel beside the page: the same header and parts as on its own page, one thing at a time. */
export function BesidePanel({ name, wide, width, close }: BesidePanelProps) {
  const { reading, again } = useData(dataAddress(name), isArtifactData)
  const top = useRef<HTMLDivElement>(null)
  useEffect(() => {     // what is chosen is read from its start, by the eye and by a screen reader
    top.current?.focus()
    top.current?.scrollIntoView?.({ block: 'nearest' })
  }, [name])
  return (
    <Drawer
      open
      variant={wide ? 'persistent' : 'temporary'}
      anchor={wide ? 'right' : 'bottom'}
      onClose={close}
      slotProps={{
        paper: {
          role: wide ? 'complementary' : 'dialog',
          'aria-label': `Beside the page: ${name}`,
          sx: { boxSizing: 'border-box', p: 2, ...(wide ? { width } : { maxHeight: '85vh' }) },
        },
      }}
    >
      <Box ref={top} tabIndex={-1} aria-busy={reading.state === 'loading'} sx={{ outline: 'none' }}>
        <Stack direction="row" sx={{ justifyContent: 'space-between', mb: 1 }}>
          <Button href={pageAddress(name)} size="small">
            Open its page
          </Button>
          <IconButton aria-label="Close the panel" onClick={close} size="small">
            <CloseIcon />
          </IconButton>
        </Stack>
        {reading.state === 'loading' && <Skeleton variant="rounded" height={200} />}
        {reading.state === 'not read' && <NotRead what={name} again={again} />}
        {reading.state === 'read' && <ArtifactParts key={name} data={reading.data} inPanel />}
      </Box>
    </Drawer>
  )
}
