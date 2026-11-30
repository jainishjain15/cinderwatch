import test from 'node:test';
import assert from 'node:assert/strict';
import {escapeHTML,filterRecords,safeURL,buildMetrics,csv} from './core.js';
import * as demo from './demo.js';
test('untrusted evidence is escaped before insertion into HTML',()=>assert.equal(escapeHTML('<img onerror="x">&'), '&lt;img onerror=&quot;x&quot;&gt;&amp;'));
test('reference links reject script URLs and embedded credentials',()=>{assert.equal(safeURL('javascript:alert(1)'),null);assert.equal(safeURL('https://user:secret@example.com'),null);assert.equal(safeURL('https://attack.mitre.org/'),'https://attack.mitre.org/');});
test('search and severity filters intersect and empty filters show all',()=>{assert.equal(filterRecords(demo.threats,'powershell','high').length,1);assert.equal(filterRecords(demo.threats,'powershell','low').length,0);assert.equal(filterRecords(demo.threats).length,5);assert.equal(filterRecords(demo.threats,'<script>').length,0);});
test('metrics derive from actual rows including zero records',()=>{const m=buildMetrics(demo.threats,demo.scans,demo.documents,0);assert.equal(m.total_scans,3);assert.equal(m.severity_distribution.medium,2);assert.equal(m.total_threats,5);assert.equal(buildMetrics([],[],[],0).total_threats,0);});
test('CSV quotes fields and neutralizes spreadsheet formula injection',()=>assert.equal(csv([['=HYPERLINK("x")','a,b','line\nbreak']]),'"\'=HYPERLINK(""x"")","a,b","line\nbreak"'));
