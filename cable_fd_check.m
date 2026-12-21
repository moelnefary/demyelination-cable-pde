% cable_fd_check.m — independent Octave/MATLAB implementation of the vertex-centred
% finite-difference scheme (paper Eq. 9). Reproduces Table II (grid convergence of the
% uniform sealed cable) and the five s = 0.99 probe peaks of the three-segment cable (Fig. 2).
% Units: x in um, t in ms, u in mV, current in pA (same as the Python code).
%
% Run:  octave --no-gui --eval cable_fd_check     (or: docker run ... gnuoctave/octave)

function cable_fd_check()
  % ---- parameters (Table I, d = 1 um, g = 0.6) ----
  d = 1.0; g = 0.6;
  ra = 4*110/(pi*(d*1e-4)^2);              % Ohm/cm
  rm_my = 130e6*log(1/g);  cm_my = 3.6e-12/log(1/g);
  rm_bare = (38.9e-4*sqrt(d))^2*ra;  cm_bare = 33e-6/rm_bare;
  Ip = 50*pi*d*1.0;  Tp = 0.1;

  % ---- Table II: steady state of a uniform sealed cable, L = 5 mm, I0 = 100 pA ----
  L = 5000; I0 = 100; Ns = [25 50 100 200 400];
  labels = {'lambda=689', 'lambda=488'};  svals = [0 0.5];
  err = zeros(numel(Ns), 2);
  for c = 1:2
    s = svals(c); rm = (1-s)*rm_my + s*rm_bare; cm = (1-s)*cm_my + s*cm_bare;
    lam = sqrt(rm/ra)*1e4;
    for i = 1:numel(Ns)
      N = Ns(i); h = L/N; x = (0:N)'*h;
      [K, G, ~] = vc_system(rm*ones(N,1), cm*ones(N,1), ra, h);
      b = zeros(N+1,1); b(1) = I0;
      u = (K + spdiags(G, 0, N+1, N+1)) \ b;
      ue = I0*ra*lam*1e-13*cosh((L-x)/lam)/sinh(L/lam);
      err(i,c) = sqrt(sum((u-ue).^2)/sum(ue.^2));
    end
  end
  printf('Table II (Octave, vertex-centred FD)\n%5s %12s %6s %12s %6s\n', 'N', labels{1}, 'ord', labels{2}, 'ord');
  for i = 1:numel(Ns)
    if i == 1, o = [NaN NaN]; else, o = log(err(i-1,:)./err(i,:))/log(2); end
    printf('%5d %12.3e %6.2f %12.3e %6.2f\n', Ns(i), err(i,1), o(1), err(i,2), o(2));
  end

  % ---- Three-segment cable 500/200/500 um, s = 0.99: Hann-pulse transient, probe peaks ----
  s = 0.99; h = 1.0; dt = 0.0005; T = 2.0;
  rm_d = (1-s)*rm_my + s*rm_bare; cm_d = (1-s)*cm_my + s*cm_bare;
  n1 = round(500/h); n2 = round(200/h);
  cell_rm = [rm_my*ones(n1,1); rm_d*ones(n2,1); rm_my*ones(n1,1)];
  cell_cm = [cm_my*ones(n1,1); cm_d*ones(n2,1); cm_my*ones(n1,1)];
  [K, G, C] = vc_system(cell_rm, cell_cm, ra, h);
  N = numel(C);
  A = -spdiags(1./C, 0, N, N) * (K + spdiags(G, 0, N, N));
  I = speye(N);
  [L5, U5, P5, Q5] = lu(I - 0.5*dt*A);  B5 = I + 0.5*dt*A;
  [L1, U1, P1, Q1] = lu(I - dt*A);
  probes = round([0 300 500 700 900]/h) + 1;
  nsteps = round(T/dt); np_ = round(Tp/dt);
  u = zeros(N,1); peak = zeros(1, numel(probes));
  for k = 0:nsteps-1
    be = (k < 4) || (k >= np_ && k < np_+4);          % Rannacher start-up
    if be, rhs = u; else, rhs = B5*u; end
    if k < np_
      rhs(1) = rhs(1) + dt*Ip*sin(pi*(k+0.5)*dt/Tp)^2/C(1);
    end
    if be, u = Q1*(U1\(L1\(P1*rhs))); else, u = Q5*(U5\(L5\(P5*rhs))); end
    peak = max(peak, u(probes)');
  end
  printf('\nThree-segment cable, s = 0.99: peaks at x = 0, 300, 500, 700, 900 um (mV)\n');
  printf('  %.4f', peak); printf('\n');
end

function [K, G, C] = vc_system(cell_rm, cell_cm, ra, h)
  % Cells -> vertices: each vertex carries the leak and capacitance of its two half cells.
  gc = 1e5 ./ cell_rm;  cc = cell_cm * 1e8;
  n = numel(gc); N = n + 1;
  G = zeros(N,1); C = zeros(N,1);
  G(1:n) += gc*h/2;  G(2:N) += gc*h/2;
  C(1:n) += cc*h/2;  C(2:N) += cc*h/2;
  k = (1e13/ra/h) * ones(n,1);
  main = zeros(N,1); main(1:n) += k; main(2:N) += k;
  K = spdiags([[-k; 0], main, [0; -k]], [-1 0 1], N, N);
end
