import froggerlib
import pygame

HALFGAP = 5
LANESIZE = 50


class Frogger():
    def __init__(self, width, height):
        self.mwidth = width
        self.mheight = height
        self.game_over = False
        self._frog = froggerlib.Frog(
            self.mwidth / 2-20,
            self.mheight-45,
            40,
            40,
            self.mwidth / 2-20,
            self.mheight-45,
            20,
            hg=LANESIZE,
            vg=LANESIZE
        )

        #stage
        self.stage1 = froggerlib.Stage(
            0,
            550,
            800,
            LANESIZE
        )
        self.stage2 = froggerlib.Stage(
            0,
            500,
            800,
            LANESIZE
        )

        self.stage3 = froggerlib.Stage(
            0,
            450,
            800,
            LANESIZE
        )
        self.stage4 = froggerlib.Stage(
            0,
            400,
            800,
            LANESIZE
        )

        self.stage5 = froggerlib.Stage(
            0,
            350,
            800,
            LANESIZE
        )

        self.stage6 = froggerlib.Stage(
            0,
            300,
            800,
            LANESIZE
        )

        #land
        self.lane1 = froggerlib.Stage(
            0,
            547.5,
            800,
            5
        )

        self.lane2 = froggerlib.Stage(
            0,
            497.5,
            800,
            5
        )

        self.lane3 = froggerlib.Stage(
            0,
            447.5,
            800,
            5
        )

        self.lane4 = froggerlib.Stage(
            0,
            397.5,
            800,
            5
        )

        self.lane5 = froggerlib.Stage(
            0,
            347.5,
            800,
            5
        )

        #car
        self._car1 = []
        for i in range(4):
            car = froggerlib.Car(
                200*i,
                505,
                40,
                40,
                800,
                505,
                3,
            )
            self._car1.append(car)

        self._car2 = []
        for i in range(3):
            car = froggerlib.Car(
                (800/3) * i,
                455,
                40,
                40,
                800,
                455,
                5,
            )
            self._car2.append(car)

        self._car3 = []
        for i in range(4):
            car = froggerlib.Car(
                800-(800 / 4) * i,
                405,
                40,
                40,
                0,
                405,
                3,
            )
            self._car3.append(car)

        self._car4 = []
        for i in range(3):
            car = froggerlib.Car(
                800 - (800 / 3) * i,
                355,
                40,
                40,
                0,
                355,
                7,
            )
            self._car4.append(car)
            
        #water
        self.water = froggerlib.Water(
            0,
            50,
            800,
            250)

        #turtle
        self.turtle1 = []
        for i in range(3):
            tur = froggerlib.Turtle(
                (890/3)*i,
                255,
                80,
                40,
                -90,
                255 ,
                3)
            self.turtle1.append(tur)

        self.turtle2 = []
        for i in range(6):
            tur = froggerlib.Turtle(
                (880 / 6) * i,
                105,
                40+40*(i%2),
                40,
                -80,
                105,
                3)
            self.turtle2.append(tur)
        
        #log
        self.log1 = []
        for i in range(3):
            log = froggerlib.Log(
                (800/3)*i,
                205,
                120+40*i,
                40,
                800,
                205 ,
                3)
            self.log1.append(log)

        self.log2 = []
        for i in range(3):
            log = froggerlib.Log(
                (920 / 3) * i,
                155,
                120,
                40,
                800,
                155,
                5)
            self.log2.append(log)

        self.log3 = []
        for i in range(4):
            log = froggerlib.Log(
                (960 / 4) * i,
                55,
                120+40*(i%2),
                40,
                -160,
                55,
                7)
            self.log3.append(log)

        #grass
        self.grass = froggerlib.Grass(
            0,
            5,
            800,
            45,
        )

        #home

        self.home = []
        for i in range(5):
            home = froggerlib.Home(
            100+180*i,
            5,
            80,
            45,
            )
            self.home.append(home)

    def evolve(self, dt):
        if self.game_over:
            return

        self._frog.move()

        for i in self._car1:
            i.move()
            if i.atDesiredLocation():
                i.setX(0)
            if i.hits(self._frog):
                self.game_over = True

        for i in self._car2:
            i.move()
            if i.atDesiredLocation():
                i.setX(0)
            if i.hits(self._frog):
                self.game_over = True

        for i in self._car3:
            i.move()
            if i.atDesiredLocation():
                i.setX(800)
            if i.hits(self._frog):
                self.game_over = True

        for i in self._car4:
            i.move()
            if i.atDesiredLocation():
                i.setX(800)
            if i.hits(self._frog):
                self.game_over = True
        
        if self.water.hits(self._frog):
            self.game_over = True

        for i in self.turtle1:
            i.move()
            i.supports(self._frog)
            if i.atDesiredLocation():
                i.setX(800)

        for i in self.turtle2:
            i.move()
            i.supports(self._frog)
            if i.atDesiredLocation():
                i.setX(800)

        for i in self.log1:
            i.move()
            i.supports(self._frog)
            if i.atDesiredLocation():
                i.setX(-220)

        for i in self.log2:
            i.move()
            i.supports(self._frog)
            if i.atDesiredLocation():
                i.setX(-120)

        for i in self.log3:
            i.move()
            i.supports(self._frog)
            if i.atDesiredLocation():
                i.setX(960)

        if self.grass.hits(self._frog):
            self.game_over = True

        for i in self.home:
            if i.hits(self._frog):
                print('You win!')
                self.game_over = True

        if self._frog.outOfBounds(self.mwidth, self.mheight):
            self.game_over = True
            
            
            

    def draw(self, surface):
        surface.fill((0, 255, 0))
        rect0 = pygame.Rect(int(self.stage1.getX()), int(self.stage1.getY()),
                           int(self.stage1.getWidth()), int(self.stage1.getHeight()))
        pygame.draw.rect(surface, (171, 106, 171), rect0, 0)

        rect1 = pygame.Rect(int(self.stage2.getX()), int(self.stage2.getY()),
                           int(self.stage2.getWidth()), int(self.stage2.getHeight()))
        pygame.draw.rect(surface, (14, 13, 14), rect1, 0)

        rect2 = pygame.Rect(int(self.stage3.getX()), int(self.stage3.getY()),
                           int(self.stage3.getWidth()), int(self.stage3.getHeight()))
        pygame.draw.rect(surface, (14, 13, 14), rect2, 0)

        rect3 = pygame.Rect(int(self.stage4.getX()), int(self.stage4.getY()),
                           int(self.stage4.getWidth()), int(self.stage4.getHeight()))
        pygame.draw.rect(surface, (14, 13, 14), rect3, 0)

        rect4 = pygame.Rect(int(self.stage5.getX()), int(self.stage5.getY()),
                           int(self.stage5.getWidth()), int(self.stage5.getHeight()))
        pygame.draw.rect(surface, (14, 13, 14), rect4, 0)

        rect5 = pygame.Rect(int(self.stage6.getX()), int(self.stage6.getY()),
                           int(self.stage6.getWidth()), int(self.stage6.getHeight()))
        pygame.draw.rect(surface, (171, 106, 171), rect5, 0)



        rect00 = pygame.Rect(int(self.lane1.getX()), int(self.lane1.getY()),
                           int(self.lane1.getWidth()), int(self.lane1.getHeight()))
        pygame.draw.rect(surface, (255, 255, 255), rect00, 0)

        rect01 = pygame.Rect(int(self.lane2.getX()), int(self.lane2.getY()),
                           int(self.lane2.getWidth()), int(self.lane2.getHeight()))
        pygame.draw.rect(surface, (255, 255, 255), rect01, 0)

        rect02 = pygame.Rect(int(self.lane3.getX()), int(self.lane3.getY()),
                           int(self.lane3.getWidth()), int(self.lane3.getHeight()))
        pygame.draw.rect(surface, (255, 255, 255), rect02, 0)

        rect03 = pygame.Rect(int(self.lane4.getX()), int(self.lane4.getY()),
                           int(self.lane4.getWidth()), int(self.lane4.getHeight()))
        pygame.draw.rect(surface, (255, 255, 255), rect03, 0)

        rect04 = pygame.Rect(int(self.lane5.getX()), int(self.lane5.getY()),
                           int(self.lane5.getWidth()), int(self.lane5.getHeight()))
        pygame.draw.rect(surface, (255, 255, 255), rect04, 0)
        
        rect000 = pygame.Rect(int(self.water.getX()), int(self.water.getY()),
                            int(self.water.getWidth()), int(self.water.getHeight()))
        pygame.draw.rect(surface, (0, 0, 255), rect000, 0)

        self.draw2(surface, (30, 132, 73), self.turtle1)
        self.draw2(surface, (30, 132, 73), self.turtle2)

        self.draw2(surface, (160, 64, 0), self.log1)
        self.draw2(surface, (160, 64, 0), self.log2)
        self.draw2(surface, (160, 64, 0), self.log3)

        grass_rect = pygame.Rect(int(self.grass.getX()), int(self.grass.getY()),
                                int(self.grass.getWidth()), int(self.grass.getHeight()))
        pygame.draw.rect(surface, (0, 255, 0), grass_rect, 0)

        self.draw2(surface, (251, 252, 252), self.home)

        frog_rect = pygame.Rect(int(self._frog.getX()), int(self._frog.getY()),
                                int(self._frog.getWidth()), int(self._frog.getHeight()))
        pygame.draw.rect(surface, (108, 52, 131), frog_rect, 0)
        
        self.draw2(surface,(255,0,0),self._car1)
        self.draw2(surface, (255, 0, 0), self._car2)
        self.draw2(surface, (255, 0, 0), self._car3)
        self.draw2(surface, (255, 0, 0), self._car4)


    def draw2(self,surface,color,obj):
        for i in obj:
            car_rect = pygame.Rect(int(i.getX()), int(i.getY()),
                                    int(i.getWidth()), int(i.getHeight()))
            pygame.draw.rect(surface, color, car_rect, 0)


    def actOnPressUP(self):
        self._frog.up()

    def actOnPressDOWN(self):
        self._frog.down()

    def actOnPressLEFT(self):
        self._frog.left()

    def actOnPressRIGHT(self):
        self._frog.right()



