import ExpandMoreIcon from '@mui/icons-material/ExpandMore'
import Box from '@mui/material/Box'
import Button from '@mui/material/Button'
import Chip from '@mui/material/Chip'
import Collapse from '@mui/material/Collapse'
import Stack from '@mui/material/Stack'
import Table from '@mui/material/Table'
import TableBody from '@mui/material/TableBody'
import TableCell from '@mui/material/TableCell'
import TableRow from '@mui/material/TableRow'
import Typography from '@mui/material/Typography'
import { Fragment, useId, useState } from 'react'
import type { ArtifactData, ArtifactField } from './artifactData.ts'
import { StatusChip } from './StatusChip.tsx'
import { ThingLink } from './ThingLink.tsx'
import { headed, raisedBy } from './words.ts'

function Fields({ fields }: { fields: ArtifactField[] }) {
  return (
    <Table size="small" aria-label="All fields">
      <TableBody>
        {fields.map(({ name, values }) => (
          <TableRow key={name}>
            <TableCell component="th" scope="row" sx={{ width: '1%', whiteSpace: 'nowrap', color: 'text.secondary' }}>
              {name.replaceAll('_', ' ')}
            </TableCell>
            <TableCell sx={{ overflowWrap: 'anywhere' }}>
              {values.length === 0 && 'none'}
              {values.map(({ said, opens }, at) => (
                <Fragment key={at}>
                  {at > 0 && ', '}
                  <ThingLink opens={opens} name={said}>
                    {said}
                  </ThingLink>
                </Fragment>
              ))}
            </TableCell>
          </TableRow>
        ))}
      </TableBody>
    </Table>
  )
}

interface ArtifactHeaderProps {
  data: ArtifactData
  /** the level of its title among the headings of the page */
  level: 'h1' | 'h2'
}

/** The one header of every kind of artifact: its kind, name and status, who raised an item, its title, and all its fields when opened. */
export function ArtifactHeader({ data, level }: ArtifactHeaderProps) {
  const [open, setOpen] = useState(false)
  const id = useId()
  const { name, title } = headed(data)
  const raised = raisedBy(data)
  return (
    <Box component="header">
      <Stack direction="row" spacing={1} sx={{ alignItems: 'center', flexWrap: 'wrap', overflowWrap: 'anywhere' }}>
        <Typography variant="body2" color="textSecondary">
          {/* the name of a decision says its kind */}
          {data.kind !== 'design-decision' && `${data.kind} `}
          <strong>{name}</strong>
        </Typography>
        {data.status && <StatusChip status={data.status} />}
        {raised && <Chip component="span" label={raised} size="small" variant="outlined" />}
      </Stack>
      <Typography component={level} variant="h1" sx={{ mt: 0.5, overflowWrap: 'anywhere' }}>
        {title}
      </Typography>
      {data.fields.length > 0 && (
        <>
          <Button
            size="small"
            aria-expanded={open}
            aria-controls={open ? id : undefined}
            onClick={() => setOpen(!open)}
            endIcon={<ExpandMoreIcon sx={{ transform: open ? 'rotate(180deg)' : 'none' }} />}
            sx={{ ml: -0.5, mt: 0.5 }}
          >
            {open ? 'Hide the fields' : 'All fields'}
          </Button>
          <Collapse in={open} id={id} unmountOnExit>
            <Fields fields={data.fields} />
          </Collapse>
        </>
      )}
    </Box>
  )
}
