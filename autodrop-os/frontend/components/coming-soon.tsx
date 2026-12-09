import { Card, CardContent } from "@/components/ui/card";

export function ComingSoon({ title, phase, children }: { title: string; phase: number; children: React.ReactNode }) {
  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold tracking-tight">{title}</h1>
      <Card>
        <CardContent className="p-8 text-sm text-muted-foreground">
          <p className="mb-2 font-medium text-foreground">Chega na Fase {phase}</p>
          {children}
        </CardContent>
      </Card>
    </div>
  );
}
