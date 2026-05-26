package com.hiresense.authservice.service;

import com.hiresense.authservice.config.JwtTokenProvider;
import com.hiresense.authservice.dto.AuthResponse;
import com.hiresense.authservice.dto.LoginRequest;
import com.hiresense.authservice.dto.RegisterRequest;
import com.hiresense.authservice.dto.RefreshTokenRequest;
import com.hiresense.authservice.model.RefreshTokenEntity;
import com.hiresense.authservice.model.UserEntity;
import com.hiresense.authservice.repository.RefreshTokenRepository;
import com.hiresense.authservice.repository.UserRepository;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

import java.time.Instant;
import java.util.Set;

@Service
public class AuthService {

    private final AuthenticationManager authenticationManager;
    private final JwtTokenProvider tokenProvider;
    private final UserRepository userRepository;
    private final RefreshTokenRepository refreshTokenRepository;
    private final PasswordEncoder passwordEncoder;

    public AuthService(AuthenticationManager authenticationManager,
            JwtTokenProvider tokenProvider,
            UserRepository userRepository,
            RefreshTokenRepository refreshTokenRepository,
            PasswordEncoder passwordEncoder) {
        this.authenticationManager = authenticationManager;
        this.tokenProvider = tokenProvider;
        this.userRepository = userRepository;
        this.refreshTokenRepository = refreshTokenRepository;
        this.passwordEncoder = passwordEncoder;
    }

    public AuthResponse login(LoginRequest request) {
        Authentication authentication = authenticationManager.authenticate(
                new UsernamePasswordAuthenticationToken(request.getUsername(), request.getPassword()));

        UserEntity user = userRepository.findByUsername(request.getUsername())
                .orElseThrow(() -> new IllegalArgumentException("Invalid credentials"));

        String accessToken = tokenProvider.createAccessToken(user.getUsername(), user.getRoles().stream().toList());
        String refreshToken = tokenProvider.createRefreshToken(user.getUsername());

        RefreshTokenEntity refreshEntity = new RefreshTokenEntity();
        refreshEntity.setToken(refreshToken);
        refreshEntity.setUser(user);
        refreshEntity.setExpiresAt(Instant.now().plusMillis(43200L * 60 * 1000));
        refreshTokenRepository.save(refreshEntity);

        return new AuthResponse(accessToken, refreshToken);
    }

    public AuthResponse refreshToken(RefreshTokenRequest request) {
        RefreshTokenEntity tokenEntity = refreshTokenRepository.findByToken(request.getRefreshToken())
                .orElseThrow(() -> new IllegalArgumentException("Refresh token not found"));

        if (tokenEntity.getExpiresAt().isBefore(Instant.now())) {
            refreshTokenRepository.delete(tokenEntity);
            throw new IllegalArgumentException("Refresh token expired");
        }

        UserEntity user = tokenEntity.getUser();
        String accessToken = tokenProvider.createAccessToken(user.getUsername(), user.getRoles().stream().toList());
        return new AuthResponse(accessToken, request.getRefreshToken());
    }

    public void register(RegisterRequest request) {
        if (userRepository.existsByUsername(request.getUsername())) {
            throw new IllegalArgumentException("Username already exists");
        }
        if (userRepository.existsByEmail(request.getEmail())) {
            throw new IllegalArgumentException("Email already registered");
        }

        UserEntity user = new UserEntity();
        user.setUsername(request.getUsername());
        user.setEmail(request.getEmail());
        user.setPassword(passwordEncoder.encode(request.getPassword()));
        user.setRoles(Set.of("ROLE_USER"));
        userRepository.save(user);
    }
}
