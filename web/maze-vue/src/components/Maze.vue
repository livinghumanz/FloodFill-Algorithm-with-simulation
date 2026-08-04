<template>
  <div class="maze-wrap">
    <canvas ref="canvas" @click="onClick" @contextmenu.prevent="onRightClick"></canvas>
  </div>
</template>

<script>
export default {
  name: 'Maze',
  props: { rows: {type: Number, required: true}, cols: {type: Number, required: true}, start: {type: Array, required: true}, goal: {type: Array, required: true} },
  emits: ['status'],
  data() {
    return {
      canvasWidth: 800,
      canvasHeight: 600,
      cellSize: 40,
      offset: 20,
      maze: {},
      bot: { r: 0, c: 0, dir: 'N' }
    }
  },
  mounted() {
    this.canvas = this.$refs.canvas
    this.ctx = this.canvas.getContext('2d')
    window.addEventListener('keydown', this.onKey)
    this.generate(this.rows, this.cols, this.start, this.goal)
    this.resizeCanvas()
    window.addEventListener('resize', this.resizeCanvas)
  },
  beforeUnmount() {
    window.removeEventListener('keydown', this.onKey)
    window.removeEventListener('resize', this.resizeCanvas)
  },
  methods: {
    resizeCanvas() {
      const maxW = Math.min(window.innerWidth - 40, 1000)
      const maxH = Math.min(window.innerHeight - 160, 800)
      this.canvasWidth = maxW
      this.canvasHeight = maxH
      this.canvas.width = this.canvasWidth
      this.canvas.height = this.canvasHeight
      this.cellSize = Math.max(18, Math.floor((Math.min(this.canvasWidth, this.canvasHeight) - this.offset*2) / Math.max(this.rows, this.cols)))
      this.draw()
    },
    generate(rows, cols, start, goal) {
      this.rows = rows
      this.cols = cols
      this.start = start.slice(0,2)
      this.goal = goal.slice(0,2)
      this.initMaze()
      this.generateMaze()
      this.bot.r = this.start[0]
      this.bot.c = this.start[1]
      this.bot.dir = 'N'
      this.draw()
      this.$emit('status', `Maze ${rows}x${cols} generated. Start: ${this.start} Goal: ${this.goal}`)
    },
    regenerate() { this.generate(this.rows, this.cols, this.start, this.goal) },
    initMaze() {
      this.maze = {}
      for (let r=0;r<this.rows;r++) for (let c=0;c<this.cols;c++) this.maze[`${r},${c}`] = [1,1,1,1]
    },
    generateMaze() {
      // randomized DFS
      const stack = [[0,0]]
      const visited = new Set(['0,0'])
      const dirs = [[-1,0,0,2],[0,1,1,3],[1,0,2,0],[0,-1,3,1]]
      while (stack.length) {
        const [r,c] = stack[stack.length-1]
        const neighbors = []
        for (const [dr,dc,wi,oi] of dirs) {
          const nr=r+dr, nc=c+dc
          if (nr>=0&&nr<this.rows&&nc>=0&&nc<this.cols&&!visited.has(`${nr},${nc}`)) neighbors.push([nr,nc,wi,oi])
        }
        if (neighbors.length) {
          const pick = neighbors[Math.floor(Math.random()*neighbors.length)]
          const [nr,nc,wi,oi] = pick
          this.maze[`${r},${c}`][wi]=0
          this.maze[`${nr},${nc}`][oi]=0
          visited.add(`${nr},${nc}`)
          stack.push([nr,nc])
        } else stack.pop()
      }
    },
    draw() {
      const ctx = this.ctx
      ctx.clearRect(0,0,this.canvasWidth,this.canvasHeight)
      const cs = this.cellSize
      const off = this.offset
      // center grid
      const gridW = this.cols*cs
      const gridH = this.rows*cs
      const startX = Math.floor((this.canvasWidth - gridW)/2)
      const startY = Math.floor((this.canvasHeight - gridH)/2)

      // cells
      for (let r=0;r<this.rows;r++){
        for (let c=0;c<this.cols;c++){
          const x1 = startX + c*cs, y1 = startY + r*cs
          ctx.fillStyle = '#ffffff'
          ctx.fillRect(x1+1,y1+1,x1+cs-2,y1+cs-2)
          ctx.strokeStyle = '#e6e6e6'
          ctx.strokeRect(x1+1,y1+1,x1+cs-2,y1+cs-2)
        }
      }

      // start & goal
      const [sr,sc] = this.start
      const [gr,gc] = this.goal
      ctx.fillStyle = '#dff0d8'
      ctx.fillRect(startX+sc*cs+4, startY+sr*cs+4, cs-8, cs-8)
      ctx.fillStyle = '#fff3cd'
      ctx.fillRect(startX+gc*cs+4, startY+gr*cs+4, cs-8, cs-8)

      // walls
      ctx.strokeStyle = '#222'
      ctx.lineWidth = 3
      for (let r=0;r<this.rows;r++){
        for (let c=0;c<this.cols;c++){
          const walls = this.maze[`${r},${c}`]
          const x1 = startX + c*cs, y1 = startY + r*cs
          const x2 = x1 + cs, y2 = y1 + cs
          if (walls[0]) { ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x2,y1); ctx.stroke() }
          if (walls[1]) { ctx.beginPath(); ctx.moveTo(x2,y1); ctx.lineTo(x2,y2); ctx.stroke() }
          if (walls[2]) { ctx.beginPath(); ctx.moveTo(x1,y2); ctx.lineTo(x2,y2); ctx.stroke() }
          if (walls[3]) { ctx.beginPath(); ctx.moveTo(x1,y1); ctx.lineTo(x1,y2); ctx.stroke() }
        }
      }

      // draw bot (triangle)
      const cx = startX + this.bot.c*cs + cs/2
      const cy = startY + this.bot.r*cs + cs/2
      this.drawBot(ctx, cx, cy, cs)
    },
    drawBot(ctx, cx, cy, cs) {
      const size = Math.max(8, cs*0.28)
      const pts = [[size,0],[-size*0.6,-size*0.6],[-size*0.6,size*0.6]]
      const angMap = { 'W': -90, 'N': 0, 'E': 90, 'S': 180 }
      const ang = (angMap[this.bot.dir]||0) * (Math.PI/180)
      ctx.fillStyle = '#e74c3c'
      ctx.strokeStyle = '#2c3e50'
      ctx.lineWidth = 2
      ctx.beginPath()
      for (let i=0;i<pts.length;i++){
        const [x,y]=pts[i]
        const rx = cx + x*Math.cos(ang) - y*Math.sin(ang)
        const ry = cy + x*Math.sin(ang) + y*Math.cos(ang)
        if (i===0) ctx.moveTo(rx,ry); else ctx.lineTo(rx,ry)
      }
      ctx.closePath(); ctx.fill(); ctx.stroke()
      // pointer
      const tipX = cx + size*Math.cos(ang)
      const tipY = cy + size*Math.sin(ang)
      ctx.beginPath(); ctx.moveTo(cx,cy); ctx.lineTo(tipX,tipY); ctx.strokeStyle='#2980b9'; ctx.lineWidth=3; ctx.stroke()
    },
    onKey(e){
      if (e.key === 'ArrowUp') this.moveForward()
      else if (e.key === 'ArrowLeft') { this.turnLeft(); this.draw(); }
      else if (e.key === 'ArrowRight') { this.turnRight(); this.draw(); }
      else if (e.key.toLowerCase()==='u') { this.uTurn(); this.draw(); }
    },
    moveForward(){
      const dirIdx = { 'W':0,'N':1,'E':2,'S':3 }[this.bot.dir]
      const walls = this.maze[`${this.bot.r},${this.bot.c}`]
      if (walls[dirIdx]) { this.$emit('status','Blocked by wall'); return }
      const deltas = { 'W':[-1,0],'N':[0,1],'E':[1,0],'S':[0,-1] }
      const [dr,dc] = deltas[this.bot.dir]
      this.bot.r += dr; this.bot.c += dc
      this.draw()
      if (this.bot.r===this.goal[0] && this.bot.c===this.goal[1]) this.$emit('status','Reached goal!')
      else this.$emit('status',`Bot: (${this.bot.r},${this.bot.c}) dir:${this.bot.dir}`)
    },
    turnLeft(){ const order=['W','N','E','S']; let i=order.indexOf(this.bot.dir); this.bot.dir=order[(i-1+4)%4] },
    turnRight(){ const order=['W','N','E','S']; let i=order.indexOf(this.bot.dir); this.bot.dir=order[(i+1)%4] },
    uTurn(){ const order=['W','N','E','S']; let i=order.indexOf(this.bot.dir); this.bot.dir=order[(i+2)%4] },
    onClick(e){
      // left click -> set start
      const rect = this.canvas.getBoundingClientRect()
      const x = e.clientX - rect.left, y = e.clientY - rect.top
      const cs = this.cellSize
      const gridW = this.cols*cs, gridH = this.rows*cs
      const sx = Math.floor((this.canvasWidth - gridW)/2)
      const sy = Math.floor((this.canvasHeight - gridH)/2)
      const c = Math.floor((x - sx)/cs), r = Math.floor((y - sy)/cs)
      if (r>=0&&r<this.rows&&c>=0&&c<this.cols){ this.start=[r,c]; this.bot.r=r; this.bot.c=c; this.draw(); this.$emit('status', `Start set to ${this.start}`) }
    },
    onRightClick(e){
      // right click -> set goal
      const rect = this.canvas.getBoundingClientRect()
      const x = e.clientX - rect.left, y = e.clientY - rect.top
      const cs = this.cellSize
      const gridW = this.cols*cs, gridH = this.rows*cs
      const sx = Math.floor((this.canvasWidth - gridW)/2)
      const sy = Math.floor((this.canvasHeight - gridH)/2)
      const c = Math.floor((x - sx)/cs), r = Math.floor((y - sy)/cs)
      if (r>=0&&r<this.rows&&c>=0&&c<this.cols){ this.goal=[r,c]; this.draw(); this.$emit('status', `Goal set to ${this.goal}`) }
    }
  }
}
</script>

<style scoped>
.maze-wrap{display:flex;justify-content:center}
canvas{border-radius:8px;background:#f8fafc;box-shadow:0 6px 18px rgba(35,40,50,0.08)}
</style>
